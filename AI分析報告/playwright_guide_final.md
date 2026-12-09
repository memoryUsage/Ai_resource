# Playwright 前端自動化測試指引(Python + pytest-playwright,本地留存版)

> 適用讀者:具備基本前端知識、尚未熟悉 Playwright 的團隊成員。
> 主要使用情境:**在本機執行測試,並把結果(報告、trace、影片、截圖、診斷檔)保留在本地**。CI/CD 為選用附錄(第 19 章)。

---

## 0. 文件說明

### 0.1 版本聲明

- 本指引所有指令、參數、面板名稱可能隨版本變動,**一律以專案實際安裝的 Playwright 與 pytest-playwright 版本文件為準**。
- 標示「**版本相依**」的項目,請先用 `playwright --version`、`pip show pytest-playwright`、`pytest --help`、`playwright codegen --help` 核對。
- 標示「**需實測**」的項目,是依既有設計推論、尚未在你的環境驗證的行為,請照該章的實測步驟確認。

### 0.2 原生能力與外部工具的界線

- 本指引全部功能(含 `codegen`、Inspector、Trace Viewer)都是 **Playwright 本身提供**,不需要任何 AI Agent 或第三方服務。
- Playwright MCP、官方 Test Agents 等 AI 相關工具是**額外選用**的附加工具,與測試能否撰寫、執行、除錯無關,本指引不依賴它們。

### 0.3 Python 與 Node 版的差異

嚴格來說,**Playwright Test** 是 Node.js/TypeScript 的內建測試執行器(`@playwright/test`,設定檔 `playwright.config.ts`)。本指引使用 Python,執行器是 **pytest**,由 **pytest-playwright 外掛**提供 `page`、`context`、`browser` 等 fixture。瀏覽器 API 概念相同,但執行器層級功能不完全對等(對照表見第 20 章)。

---

## 1. 快速開始

### 1.1 安裝

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1

pip install -r requirements.txt
playwright install chromium
```

```text
# requirements.txt(請依團隊實際驗證過的版本鎖定,例如 pytest-playwright==x.y.z)
pytest
pytest-playwright
pytest-html
pytest-rerunfailures
pytest-xdist
python-dotenv
```

### 1.2 專案結構

```text
playwright-project/
├── .env.example
├── .gitignore
├── conftest.py
├── pytest.ini
├── requirements.txt
├── run_tests.py            # 本地留存執行腳本(第 13 章)
├── cleanup_runs.py         # 清理舊結果(第 13 章)
├── pages/
│   ├── __init__.py
│   ├── components/
│   │   └── modal.py
│   ├── login_page.py
│   └── inventory_page.py
├── tests/
│   ├── __init__.py
│   ├── test_login.py
│   └── test_checkout.py
├── runs/                   # 每次執行的結果(不入版)
├── .auth/                  # 登入狀態檔(不入版)
└── test-results/           # pytest-playwright 預設輸出(不入版)
```

### 1.3 `pytest.ini`

```ini
[pytest]
base_url = http://localhost:3000
addopts = --tracing=retain-on-failure --screenshot=only-on-failure --video=retain-on-failure
markers =
    smoke: 冒煙測試
    api: 不需瀏覽器的 API 測試
```

- 預設「失敗才保留」產物。需要全部保留時,在命令列覆蓋(第 13 章)。
- **不要**把 `--reruns` 放進預設 `addopts`:本機全域重試會掩蓋不穩定的測試。重試只在需要時由命令列加上(第 12 章)。
- 影片即使只保留失敗案例,錄製本身仍有效能成本。

### 1.4 第一個測試

```python
# tests/test_home.py
from playwright.sync_api import Page, expect


def test_home_title(page: Page) -> None:
    page.goto("/")                       # 搭配 pytest.ini 的 base_url
    expect(page).to_have_title("首頁")
```

```bash
pytest tests/test_home.py --headed      # 看著跑
pytest                                  # 全部執行(無頭)
```

`pytest-playwright` 預設**每個測試取得獨立的 context 與 page**,測試之間 Cookie、儲存空間互不影響。

---

## 2. 測試分層與組織

### 2.1 分層分工

| 層級 | 工具 | 用途 |
|---|---|---|
| 單元與元件測試 | Vitest / Jest + Testing Library(前端專案內) | 純函式、狀態、元件細節,回饋最快 |
| 端對端(E2E) | Playwright | 跨頁流程、路由、表單送出、真實瀏覽器相容性 |
| 效能與負載 | 如 Grafana k6 | 高併發與效能門檻,不以單機瀏覽器腳本取代 |

### 2.2 選取、標記與參數化

```python
# tests/test_login.py
import pytest
from playwright.sync_api import Page, expect


@pytest.mark.smoke
@pytest.mark.parametrize(
    "user,expected",
    [("standard_user", "商品"), ("locked_user", "已被鎖定")],
)
def test_login_message(page: Page, user: str, expected: str) -> None:
    page.goto("/login")
    page.get_by_label("帳號").fill(user)
    page.get_by_label("密碼").fill("secret")      # 示意;正式請用環境變數
    page.get_by_role("button", name="登入").click()
    expect(page.locator("body")).to_contain_text(expected)
```

```bash
pytest -m smoke                         # 只跑冒煙
pytest tests/test_login.py -k locked    # 依名稱篩選
pytest -x                               # 遇到第一個失敗就停
pytest --lf                             # 只重跑上次失敗的
```

- marker 需在 `pytest.ini` 註冊,避免拼字錯誤被忽略。
- pytest-playwright 另提供 `@pytest.mark.skip_browser("firefox")`、`@pytest.mark.only_browser("chromium")`(版本相依)。

---

## 3. 定位器與自動等待

**用途:** 以使用者視角找元素;動作(click、fill)會自動等待元素可見、可用、穩定。

**優先順序(官方建議):** `get_by_role` → `get_by_label` → `get_by_placeholder` → `get_by_text` → `get_by_alt_text` / `get_by_title` → `get_by_test_id`;最後才用 CSS / XPath。避免脆弱的絕對 XPath。

```python
row = page.get_by_role("row").filter(has_text="筆電")
row.get_by_role("button", name="加入購物車").click()
```

- **嚴格模式:** 定位器命中多個元素時,動作會報錯。這是提醒定位器太寬,請縮小範圍或加 `filter`,不要用 `.first` 草率蓋掉。
- **`data-testid`:** 若專案使用其他屬性名,以 `playwright.config` 之外的方式設定時,Python 版可於 `conftest.py` 用 `playwright.selectors.set_test_id_attribute("data-qa")`(版本相依)。
- **避免:** `wait_for_timeout`(固定睡眠)、不必要的 `wait_for_load_state("networkidle")`。

### 3.1 非 DOM 條件的等待

Python 版沒有 Node 版的 `expect.poll`(就我所知;請以版本文件確認)。替代做法:

```python
# (a) 等待頁面端條件
page.wait_for_function("() => window.appReady === true")

# (b) 等待並驗證實際請求
with page.expect_response(
    lambda r: "/api/orders" in r.url and r.request.method == "POST"
) as info:
    page.get_by_role("button", name="送出訂單").click()
assert info.value.status == 201

# (c) 自寫輪詢(例如等後端狀態)
import time

def poll_until(predicate, timeout=10.0, interval=0.5, message="條件未滿足"):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return
        time.sleep(interval)
    raise AssertionError(message)
```

載入指示器消失則直接用 `expect(page.get_by_test_id("spinner")).to_be_hidden()`。

---

## 4. 斷言

**用途:** `expect(...)` 會自動重試直到通過或逾時(預設約 5 秒;以版本文件為準)。

```python
from playwright.sync_api import expect

expect(page).to_have_url("**/inventory")
expect(page).to_have_title("庫存")
expect(page.get_by_role("listitem")).to_have_count(6)
expect(page.get_by_role("alert")).to_have_text("儲存成功")
expect(page.get_by_role("button", name="送出")).to_be_enabled(timeout=10_000)
```

- 一般 Python `assert` **不會自動重試**,只適用於已取得的靜態值(如 `response.status`)。
- **斷言歸屬:** 斷言留在測試案例或明確的驗證方法中,不要藏在 Page Object 的動作方法裡,讓測試意圖清楚。
- 軟斷言(`expect.soft`)與部分快照比對屬 Node 版功能;Python 是否支援請以版本文件確認。

---

## 5. 瀏覽器、跨瀏覽器、裝置與響應式

```bash
playwright install chromium firefox webkit

pytest --browser chromium --browser firefox --browser webkit
pytest --device "iPhone 13" --browser webkit
pytest --browser-channel chrome          # 使用已安裝的正式版 Chrome
```

全域 context 設定(**保留** pytest-playwright 的 trace / 影片機制):

```python
# conftest.py
import pytest

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "locale": "zh-TW",
        "timezone_id": "Asia/Taipei",
        "viewport": {"width": 1280, "height": 720},
    }
```

> **不要**在測試中直接 `browser.new_context(...)` 來改語系或視口:自行建立的 context 通常不會自動產生 trace 與影片,與第 14 章的留存目標衝突。

響應式測試(同一測試跑多種視口):

```python
import pytest
from playwright.sync_api import Page, expect

@pytest.mark.parametrize("w,h", [(390, 844), (768, 1024), (1440, 900)])
def test_nav_responsive(page: Page, w: int, h: int) -> None:
    page.set_viewport_size({"width": w, "height": h})
    page.goto("/")
    if w < 768:
        expect(page.get_by_role("button", name="選單")).to_be_visible()
    else:
        expect(page.get_by_role("navigation")).to_be_visible()
```

**注意:**
- 裝置模擬是視口、UA、觸控等環境模擬,**不等於真機測試**。
- WebKit 引擎行為接近 Safari,但不代表所有 Safari 版本。
- 跨瀏覽器會使時間倍增,建議日常只跑 Chromium,定期全跑。

---

## 6. Fixtures 與 Page Object(POM)

### 6.1 Fixture 作用域

`function`(預設)、`module`、`session`。`browser` 為 session 作用域;`context`、`page` 為 function 作用域。

### 6.2 Page Object 與注入

```python
# pages/login_page.py
from playwright.sync_api import Page


class LoginPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.username = page.get_by_label("帳號")
        self.password = page.get_by_label("密碼")
        self.submit = page.get_by_role("button", name="登入")

    def goto(self) -> None:
        self.page.goto("/login")

    def login(self, user: str, pwd: str) -> None:
        self.username.fill(user)
        self.password.fill(pwd)
        self.submit.click()
```

```python
# tests/test_login_flow.py
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_login_ok(page: Page, login_page: LoginPage, credentials) -> None:
    login_page.goto()
    login_page.login(credentials["user"], credentials["password"])
    expect(page).to_have_url("**/inventory")      # 斷言留在測試中
```

### 6.3 共用元件(Component Object)

跨頁重複區塊(Modal、導覽列、Toast)以 `root: Locator` 初始化,所有內部定位器都從 `root` 往下查。

```python
# pages/components/modal.py
from playwright.sync_api import Locator, expect


class ConfirmModal:
    def __init__(self, root: Locator) -> None:
        self.root = root
        self.confirm_button = root.get_by_role("button", name="確認")

    def confirm(self) -> None:
        self.confirm_button.click()
        expect(self.root).to_be_hidden()
```

---

## 7. 環境變數與多環境

- `.env.example` 入版,說明欄位;`.env` 與 `.env.*` 不入版(`.gitignore` 需加 `!.env.example` 反向規則,見第 13 章)。
- 敏感帳密只放本機環境檔,不寫進程式碼、報告或日誌。

```text
# .env.example
BASE_URL=http://localhost:3000
E2E_USER=
E2E_PASSWORD=
API_BASE_URL=http://localhost:3000
API_TOKEN=
```

### 7.1 `conftest.py` 完整基礎設定

```python
# conftest.py
import os
import pathlib
import uuid

import pytest
from dotenv import load_dotenv

# 先載入環境專用檔,再載入 .env(load_dotenv 預設不覆蓋已存在的變數,先載入者優先)
_env = os.getenv("TEST_ENV", "local")
load_dotenv(f".env.{_env}")
load_dotenv(".env")

from pages.login_page import LoginPage  # noqa: E402


# ---------- 基本 fixture ----------
@pytest.fixture(scope="session")
def run_tag(worker_id: str) -> str:
    """本次執行的唯一標記,用於測試資料命名,避免撞名。"""
    return f"{worker_id}-{uuid.uuid4().hex[:6]}"


@pytest.fixture(scope="session")
def credentials() -> dict:
    return {"user": os.environ["E2E_USER"], "password": os.environ["E2E_PASSWORD"]}


@pytest.fixture
def login_page(page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "locale": "zh-TW",
        "timezone_id": "Asia/Taipei",
        "viewport": {"width": 1280, "height": 720},
    }
```

> `worker_id` 由 pytest-xdist 提供;未使用 `-n` 時值為 `master`。

後續章節的 fixture(`cleanup`、`auth_state`、`api`、`diagnostics`)皆加入同一份 `conftest.py`。

---

## 8. 登入狀態重用與權限

**用途:** 登入一次,把狀態存檔,所有測試直接帶登入後狀態,省時間並避免登入頁不穩定影響其他測試。

```python
# conftest.py(續)
@pytest.fixture(scope="session")
def auth_state(browser, base_url, credentials, worker_id) -> str:
    auth_dir = pathlib.Path(".auth")
    auth_dir.mkdir(exist_ok=True)
    path = auth_dir / f"user-{_env}-{worker_id}.json"

    ctx = browser.new_context(base_url=base_url)
    page = ctx.new_page()
    page.goto("/login")
    page.get_by_label("帳號").fill(credentials["user"])
    page.get_by_label("密碼").fill(credentials["password"])
    page.get_by_role("button", name="登入").click()
    page.wait_for_url("**/inventory")
    ctx.storage_state(path=str(path))
    ctx.close()
    return str(path)


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, auth_state):   # 取代上方同名 fixture
    return {**browser_context_args, "storage_state": auth_state}
```

> 上面第二個 `browser_context_args` 會與 7.1 的同名 fixture 衝突。實作時請**合併成一個**:同時帶入 `locale`、`timezone_id`、`viewport` 與 `storage_state`。

**多角色:** 每個角色一份狀態檔(如 `admin.json`、`user.json`),以不同 fixture 或 marker 切換。

**需要未登入狀態的測試:**

```python
def test_redirect_to_login(new_context, base_url):
    ctx = new_context(storage_state=None)       # 覆蓋全域登入狀態(版本相依,請實測)
    page = ctx.new_page()
    page.goto(f"{base_url}/inventory")
    expect(page).to_have_url("**/login")
```

用 `new_context` fixture 建立的 context 仍受 trace / 影片機制管理。

**注意:**
- 狀態檔含 Cookie 與 token,**必須不入版**,且不要放在雲端同步資料夾。
- 狀態檔主要涵蓋 Cookie 與 localStorage;sessionStorage、IndexedDB 的支援程度為**版本相依**。
- token 逾期時需刪除狀態檔重新產生。
- 狀態檔放 `.auth/`,**不要**放 `tmp_path_factory`(pytest 暫存目錄會被輪替清除,不適合留存)。

---

## 9. APIRequestContext(API 測試與資料準備)

**用途:** 不經瀏覽器直接呼叫後端。用於建立/清理測試資料(比走 UI 快且穩)與 API 契約驗證。

```python
# conftest.py(續)
@pytest.fixture(scope="session")
def api(playwright):
    ctx = playwright.request.new_context(
        base_url=os.environ["API_BASE_URL"],
        extra_http_headers={"Authorization": f"Bearer {os.environ['API_TOKEN']}"},
    )
    yield ctx
    ctx.dispose()
```

```python
# tests/test_orders_api.py
import pytest
from playwright.sync_api import expect


@pytest.mark.api
def test_create_order(api) -> None:
    resp = api.post("/api/orders", data={"sku": "A-100", "qty": 2})
    expect(resp).to_be_ok()
    assert resp.json()["status"] == "created"
```

UI 測試前先用 API 建資料、結束後清理(`cleanup` 見第 11 章):

```python
def test_order_shows_in_list(page, api, cleanup) -> None:
    created = api.post("/api/orders", data={"sku": "A-100", "qty": 1}).json()
    cleanup.register("order", lambda: api.delete(f"/api/orders/{created['id']}"))
    page.goto("/orders")
    expect(page.get_by_text(str(created["id"]))).to_be_visible()
```

**注意:** 此 context 與瀏覽器分開,不共享瀏覽器 Cookie,需自行帶認證;`page.request` 則共用該頁面 context 的 Cookie。

---

## 10. Mock 與網路攔截

**用途:** 模擬 500 錯誤、延遲、空資料;封鎖無關第三方;重播 HAR。

**原則:** `page.route(...)` **必須在觸發請求前註冊**;核心主流程仍保留少量真實前後端整合測試,避免過度 Mock 掩蓋契約不一致。

```python
def test_inventory_500(page):
    page.route("**/api/inventory",
               lambda r: r.fulfill(status=500, json={"message": "server error"}))
    page.goto("/inventory")
    expect(page.get_by_role("alert")).to_contain_text("載入失敗")


def test_block_analytics(page):
    page.route("**/*analytics*", lambda r: r.abort())


def test_slow_api(page):
    import time

    def slow(route):
        time.sleep(2)
        route.continue_()

    page.route("**/api/search*", slow)
```

```python
# HAR 重播(版本相依,請以文件確認參數)
page.route_from_har("fixtures/inventory.har", url="**/api/**", not_found="fallback")
```

- Mock 過多會掩蓋前後端契約不一致;HAR 需定期更新。
- 驗證「實際發出的請求」請用第 3.1 節的 `expect_response`。

---

## 11. 測試資料管理與平行隔離

- 資料工廠提供預設欄位與局部覆寫,並自動帶入唯一標記(`run_tag`)。
- 父子關聯資源(專案 → 任務)透過協調器登記清理動作,依 **LIFO(建立順序的反向)** 刪除。

```python
# conftest.py(續)
class CleanupCoordinator:
    def __init__(self) -> None:
        self._stack: list[tuple[str, object]] = []

    def register(self, name: str, action) -> None:
        self._stack.append((name, action))

    def cleanup_all(self) -> None:
        errors: list[str] = []
        while self._stack:
            name, action = self._stack.pop()
            try:
                action()
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{name}: {exc}")
        if errors:
            raise RuntimeError("清理失敗:\n" + "\n".join(errors))


@pytest.fixture
def cleanup():
    coordinator = CleanupCoordinator()
    yield coordinator
    coordinator.cleanup_all()       # 測試失敗也會執行
```

```python
# 工廠函式範例
def make_order(run_tag: str, **overrides) -> dict:
    data = {"sku": "A-100", "qty": 1, "note": f"e2e-{run_tag}"}
    return {**data, **overrides}
```

**平行(`pytest-xdist`)隔離規則:**
- 依 `worker_id`(`gw0`、`gw1`…)與 `run_tag` 分配帳號、狀態檔與資料前綴,避免互踢或撞名。
- 禁止在平行測試中呼叫「清空全站資料」;清理只刪自己建立的資料。
- 檔案輸出使用 `tmp_path` 或帶 `worker_id` 的目錄。

---

## 12. 平行執行與重試

```bash
pytest -n auto                              # 平行(pytest-xdist)
pytest -n 4
pytest --reruns 1 --reruns-delay 1          # 需要時才加重試
```

- **平行前提:** 測試彼此獨立(資料、帳號、檔案互不干擾,見第 11 章)。
- **重試注意:**
  - 重試會隱藏不穩定(flaky)測試,不要用重試處理穩定重現的錯誤。
  - 建議記錄「靠重試才通過」的案例,定期修復(第 18 章)。
- **除錯時不要用 `-n`**,單獨跑一個測試最清楚。

---

## 13. 本地結果保留(核心章節)

### 13.1 為什麼需要獨立目錄(需實測)

依我對 pytest-playwright 設計的理解,它預設會在每次執行開始時**清空輸出目錄**(預設 `test-results/`),代表下一次執行可能覆蓋上次留下的 trace 與影片。此行為**需實測**:

```bash
pytest tests/test_x.py     # 製造一個會失敗的測試,確認產生 trace.zip
pytest tests/test_x.py     # 再跑一次,看上次的產物是否消失
```

若屬實,請改用「每次執行一個獨立資料夾」的做法。

### 13.2 目錄設計

```text
runs/
└── 20261204-153012/
    ├── report.html        # pytest-html 報告
    ├── junit.xml
    ├── console.log        # 終端機完整輸出
    └── artifacts/         # trace.zip、影片、截圖、diagnostics.txt
```

### 13.3 執行腳本 `run_tests.py`(跨平台)

```python
# run_tests.py
import datetime
import pathlib
import subprocess
import sys

run_id = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
out = pathlib.Path("runs") / run_id
out.mkdir(parents=True)

cmd = [
    sys.executable, "-m", "pytest", *sys.argv[1:],
    "--output", str(out / "artifacts"),
    "--html", str(out / "report.html"), "--self-contained-html",
    "--junitxml", str(out / "junit.xml"),
]

with open(out / "console.log", "w", encoding="utf-8") as log:
    proc = subprocess.Popen(
        cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, encoding="utf-8",
    )
    for line in proc.stdout:
        sys.stdout.write(line)
        log.write(line)

print(f"\n結果已保存:{out}")
sys.exit(proc.wait())
```

```bash
python run_tests.py                                           # 預設:失敗才留 trace/影片/截圖
python run_tests.py --tracing=on --screenshot=on --video=on   # 全部保留(存證用)
python run_tests.py -m smoke --headed
```

命令列重複指定的選項通常以後面者為準,因此可覆蓋 `pytest.ini` 的預設值(**需實測**)。

### 13.4 診斷資訊寫入檔案

```python
# conftest.py(續)
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    setattr(item, f"rep_{call.when}", outcome.get_result())


@pytest.fixture
def diagnostics(page, request, output_path):
    logs: list[str] = []
    page.on("console", lambda m: m.type == "error" and logs.append(f"console.error: {m.text}"))
    page.on("pageerror", lambda e: logs.append(f"pageerror: {e}"))
    page.on("requestfailed", lambda r: logs.append(f"requestfailed: {r.method} {r.url.split('?')[0]}"))
    page.on("response", lambda r: r.status >= 400 and logs.append(f"{r.status} {r.url.split('?')[0]}"))
    yield logs
    rep = getattr(request.node, "rep_call", None)
    if rep is not None and rep.failed:
        text = "\n".join([f"url: {page.url.split('?')[0]}", *logs])
        pathlib.Path(output_path).mkdir(parents=True, exist_ok=True)
        (pathlib.Path(output_path) / "diagnostics.txt").write_text(text, encoding="utf-8")
```

- `output_path` 是 pytest-playwright 提供的每測試輸出目錄 fixture(**版本相依**,請確認;沒有的話改用 `tmp_path` 或自行組路徑)。
- 需要診斷的測試加上 `diagnostics` 參數即可。**不要**設成 `autouse=True`,否則純 API 測試也會被迫建立瀏覽器 `page`。
- URL 已去掉 query string,避免寫入 token 或個資。

### 13.5 `.gitignore`

```gitignore
runs/
test-results/
.auth/
.env
.env.*
!.env.example
```

### 13.6 留存期限清理

```python
# cleanup_runs.py
import pathlib
import shutil

KEEP = 10   # 保留最近幾次;請依實際磁碟用量調整
base = pathlib.Path("runs")
runs = sorted(p for p in base.iterdir() if p.is_dir()) if base.exists() else []
for old in runs[:-KEEP]:
    shutil.rmtree(old)
    print("已刪除", old)
```

### 13.7 開啟留存的結果

```bash
# 報告:直接以瀏覽器開啟 report.html(連結為相對路徑,請保持整個 runs/<id>/ 資料夾完整)
playwright show-trace runs/20261204-153012/artifacts/<測試資料夾>/trace.zip
```

### 13.8 注意事項

- **報告連結為相對路徑:** `--self-contained-html` 只內嵌 CSS。報告指向 trace、影片的連結是相對路徑,單獨搬移 `report.html` 會斷連。需要歸檔時,請**整個 `runs/<id>/` 資料夾**一起壓縮保存。
- **平行與輸出目錄(需實測):** 多個 worker 共用同一輸出目錄時,是否互相清除產物無法確認。請用 `-n 2` 實測一次;若有問題,先以單進程保留完整結果。
- **磁碟用量:** 全保留的影片與 trace 累積很快,請實際跑一次後估算 `KEEP`。
- **敏感資料:** trace 含請求內容與頁面快照,`.auth/` 含 token。`runs/`、`.auth/` 視同機密,不放雲端同步資料夾、不隨報告外傳。

---

## 14. 截圖、影片與追蹤檔(Trace)

### 14.1 截圖與影片

```bash
pytest --screenshot=only-on-failure --video=retain-on-failure
```

```python
page.screenshot(path="artifacts/home.png", full_page=True)
page.get_by_role("table").screenshot(path="artifacts/table.png")
```

- 選項值:`--screenshot` 為 `on` / `off` / `only-on-failure`;`--video` 為 `on` / `off` / `retain-on-failure`(版本相依)。
- 手動截圖的路徑建議放進當次 `runs/<id>/`,避免散落。

### 14.2 Trace

**用途:** 失敗當下的 DOM 快照、動作、網路、Console,是最有效的排查工具。

| `--tracing` 值 | 行為 |
|---|---|
| `off` | 不錄製 |
| `on` | 每個測試都保留 |
| `retain-on-failure` | 只保留失敗測試(建議預設) |

手動錄製特定流程(使用自行建立的 context):

```python
def test_manual_trace(browser, base_url):
    context = browser.new_context(base_url=base_url)
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    page.goto("/orders")
    # ... 操作 ...
    context.tracing.stop(path="artifacts/orders-flow.zip")
    context.close()
```

> 若已啟用 `--tracing on` / `retain-on-failure`,pytest-playwright 會自動管理 `context` fixture 的 tracing;對同一 context 再手動 `tracing.start(...)` 可能因「已啟動」而出錯。手動錄製請用自行建立的 context,或二選一。

**注意:** `sources` 會把原始碼帶入 trace;trace 可能含敏感資料,不要放到公開位置。

---

## 15. 除錯三件套:codegen、Inspector、Trace Viewer

| 工具 | 一句話定位 | 使用時機 | 需要瀏覽器畫面? |
|---|---|---|---|
| codegen | 邊操作邊產生程式碼草稿 | 剛開始寫測試、找定位器、擷取登入狀態 | 是 |
| Inspector | 讓測試逐步執行並即時檢視 | 本機重現問題、驗證定位器、單步除錯 | 是 |
| Trace Viewer | 事後回放執行過程 | 偶發失敗、無法重現、保留的歷史結果 | 否 |

codegen 負責「寫」,Inspector 負責「現場修」,Trace Viewer 負責「事後查」。

### 15.1 codegen

```bash
# 產生 pytest 風格測試並存檔
playwright codegen --target python-pytest -o tests/test_login_draft.py http://localhost:3000/login

# 模擬手機、語系、時區
playwright codegen --device "iPhone 13" --lang zh-TW --timezone Asia/Taipei http://localhost:3000

# 視口與深色模式
playwright codegen --viewport-size "1280,720" --color-scheme dark http://localhost:3000

# 專案使用 data-qa 而非 data-testid
playwright codegen --test-id-attribute data-qa http://localhost:3000

# 擷取登入後狀態 / 載入既有狀態
playwright codegen --save-storage=.auth/user.json http://localhost:3000/login
playwright codegen --load-storage=.auth/user.json http://localhost:3000/inventory
```

`--target` 可用值(版本相依,以 `playwright codegen --help` 為準):`python`(同步腳本)、`python-async`、`python-pytest`(本指引建議)。

| 錄製視窗功能 | 說明 |
|---|---|
| Record | 開關錄製,可暫停避免錄到多餘操作 |
| Pick locator | 點選元素,只顯示其定位器,不錄成動作 |
| Assert visibility / text / value | 加入斷言 |
| Copy | 複製目前產生的程式碼 |

**草稿改寫範例:**

```python
# 錄製原始輸出(草稿)
def test_example(page: Page) -> None:
    page.goto("http://localhost:3000/login")
    page.get_by_role("textbox", name="帳號").click()
    page.get_by_role("textbox", name="帳號").fill("standard_user")
    page.get_by_role("textbox", name="密碼").click()
    page.get_by_role("textbox", name="密碼").fill("secret")
    page.get_by_role("button", name="登入").click()
```

```python
# 整理後
def test_login_success(page: Page, login_page: LoginPage, credentials) -> None:
    login_page.goto()                                           # 使用 base_url
    login_page.login(credentials["user"], credentials["password"])
    expect(page).to_have_url("**/inventory")                    # 補上錄製不會產生的斷言
```

**改寫清單:** ① 移除多餘 `.click()`(`fill` 會聚焦)② 帳密改由環境變數提供 ③ 網址改相對路徑 ④ 補斷言 ⑤ 定位器命中多筆或過度依賴文字時改用 `get_by_label` / `get_by_test_id` ⑥ 重複動作抽到 Page Object。

**注意:** 動態文字(日期、訂單編號)會被寫死;錄到的帳密會留在檔案內,提交前清除;codegen 產物僅是草稿,不要直接當正式測試。

### 15.2 Inspector

```bash
# macOS / Linux
PWDEBUG=1 pytest tests/test_login.py -k test_login_success

# Windows PowerShell
$env:PWDEBUG=1; pytest tests/test_login.py -k test_login_success

# Windows cmd
set PWDEBUG=1 && pytest tests/test_login.py -k test_login_success
```

```python
def test_checkout(page):
    page.goto("/cart")
    page.pause()          # 停在這裡並開啟 Inspector(需有頭模式)
    page.get_by_role("button", name="結帳").click()
```

```bash
pytest tests/test_checkout.py --headed     # 搭配 page.pause() 時使用
```

| Inspector 功能 | 用途 |
|---|---|
| Resume / Step over | 繼續執行,或一次一個動作 |
| Pick locator | 點元素顯示建議定位器並高亮 |
| 定位器輸入框 | 輸入或修改定位器,頁面高亮命中元素並顯示命中數量 |
| Record | 暫停時直接錄製後續操作 |
| Call Log | 顯示每個動作的等待與檢查過程 |

**除錯流程範例:** `get_by_role("button", name="送出")` 逾時 →
1. `PWDEBUG=1` 執行,停在失敗動作前。
2. 看畫面:元素是否出現?是否被彈窗遮擋?
3. 把定位器貼進輸入框看命中數:0 筆 → 名稱不符或尚未渲染,用 Pick locator 重選;多筆 → 加 `filter` 或限縮範圍。
4. 看 Call Log:若卡在「waiting for element to be enabled」,表示按鈕被停用,往前找哪個欄位未填。
5. 修好後取消 `PWDEBUG`,正常重跑確認。

`PWDEBUG=console`(頁面 DevTools 提供 `playwright` 物件)為**版本相依**,可用方法以文件為準。

**注意:**
- `PWDEBUG=1` 會以有頭模式執行並停用逾時,不要在 CI 或腳本化流程開啟。
- 除錯時不要搭配 `-n`。
- `page.pause()` 提交前要移除。建議加檢查:`grep -rn "page.pause" tests pages`(Windows 可用 `findstr /s /n "page.pause" tests\*.py pages\*.py`)。

### 15.3 Trace Viewer

```bash
playwright show-trace runs/<id>/artifacts/<測試資料夾>/trace.zip
python -m playwright show-trace <trace.zip>        # playwright 不在 PATH 時
```

也可開啟 `trace.playwright.dev` 後拖入 zip;依官方說明檔案在瀏覽器本地處理、不會上傳,但公司有資安規範時仍建議優先使用本機指令。

**介面導覽(面板名稱隨版本可能不同):**

| 區域 | 內容 | 用法 |
|---|---|---|
| 時間軸(上方) | 畫面縮圖與時間 | 滑動預覽;拖曳框選範圍,動作列表、Network、Console 會跟著過濾 |
| 動作列表(左側) | 每個動作與耗時 | 紅色為失敗動作;點選後顯示當時狀態 |
| 快照(中間) | Before / Action / After | 比對動作前後畫面;Action 標出操作位置 |
| Pick locator | 在快照上點元素取得定位器 | 驗證定位器是否命中預期 |
| Errors | 錯誤訊息與堆疊 | 先看這裡確認失敗類型 |
| Call / Log | 參數、定位器、等待與可操作性檢查 | 判斷卡在可見、可用、穩定的哪一項 |
| Console | 頁面 console 與錯誤 | 找前端 JS 例外 |
| Network | 請求、狀態碼、耗時、內容 | 找 API 失敗與延遲 |
| Source | 對應的測試程式碼行 | 需錄製 `sources` |

**排查流程:**
1. **Errors:** 確認是動作逾時還是斷言失敗。
2. **動作列表:** 找紅色動作,再往前看 1~2 步找真正起點。
3. **快照 Before / Action / After:** 看元素是否被遮擋、位移、未渲染,或定位器命中錯誤/多筆。
4. **Log:** 看等待卡在何處。
5. **Network / Console:** 查 API 狀態與前端例外。

**範例:** 訊息為 `Locator.click: Timeout 30000ms exceeded` → Before 快照發現 Cookie 同意橫幅蓋住按鈕 → Log 顯示某元素 intercepts pointer events → Network 發現設定 API 較慢、橫幅晚出現 → 修正:測試前預設同意 Cookie(用 `storage_state` 或 `add_cookies`),而非加 `wait_for_timeout`。

| 症狀 | 優先檢查 | 常見根因 |
|---|---|---|
| 點擊逾時 | Log、Before 快照 | 被遮擋、停用、尚未渲染 |
| 斷言文字不符 | Action/After、Network | 資料非預期、API 回傳不同 |
| 偶發失敗 | 比較成功與失敗的兩份 trace | 競態條件、未等待的非同步行為 |
| 找到多個元素 | Log 的 strict mode 訊息 | 定位器太寬 |

### 15.4 三工具串接流程

```text
1. 探索    playwright codegen --target python-pytest -o tests/test_x_draft.py <URL>
2. 整理    改寫成 POM + fixture,補斷言,移除寫死資料
3. 驗證    pytest tests/test_x.py --headed
4. 除錯    PWDEBUG=1 pytest tests/test_x.py -k <名稱>        (Inspector)
5. 留存    python run_tests.py                               (失敗留 trace)
6. 事後    playwright show-trace runs/<id>/artifacts/.../trace.zip
```

---

## 16. 報告器

```bash
pytest --html=reports/report.html --self-contained-html --junitxml=reports/junit.xml
```

- **HTML(`pytest-html`):** 供人閱讀。本地留存建議用第 13 章的 `run_tests.py`,自動放進 `runs/<id>/`。
- **JUnit XML:** 供 CI 平台或其他工具解析。
- 需要附加資訊(最終網址、錯誤摘要)時,可在 `pytest_runtest_makereport` 中擴充,並避免寫入 token 或敏感個資。

---

## 17. 常見瀏覽器互動速查

| 情境 | 建議做法 |
|---|---|
| iframe | `page.frame_locator("iframe#pay").get_by_label("卡號").fill("...")` |
| 新分頁/彈窗 | `with page.expect_popup() as p: link.click()` → `new_page = p.value` |
| 上傳 | `page.get_by_label("上傳").set_input_files("data/a.png")`;點擊觸發型:`with page.expect_file_chooser() as fc: btn.click()` → `fc.value.set_files(...)` |
| 下載 | `with page.expect_download() as d: btn.click()` → `d.value.save_as("artifacts/x.csv")` |
| 對話框 | 觸發前 `page.on("dialog", lambda d: d.accept())` |
| 語系/視口 | 以第 5 章 `browser_context_args` 設定,不直接 `browser.new_context` |
| 時間控制 | `page.clock`(**版本相依**,請確認) |

---

## 18. 維護與 flaky 治理

- 定位器優先語意化,與前端約定 `data-testid` 命名。
- 記錄「重試後才通過」的案例,每週處理一次;不要長期依賴重試。
- 升級 Playwright 前先在獨立分支跑完整測試,升級後重新執行 `playwright install`。
- 測試資料一律帶 `run_tag`,清理只刪自己建立的資料。
- 定期清理 `runs/`(第 13.6 節)。

---

## 19. 選用附錄:CI/CD

> 你的主要用途是本地留存,以下僅在需要時採用。

```yaml
# .github/workflows/e2e.yml
name: e2e
on: [pull_request]
jobs:
  e2e:
    runs-on: ubuntu-latest
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
      - run: pip install -r requirements.txt
      - run: playwright install --with-deps chromium
      - run: pytest -n auto --reruns 1 --html=reports/report.html --self-contained-html --junitxml=reports/junit.xml
        env:
          TEST_ENV: ci
          E2E_USER: ${{ secrets.E2E_USER }}
          E2E_PASSWORD: ${{ secrets.E2E_PASSWORD }}
      - uses: actions/upload-artifact@v4
        if: ${{ !cancelled() }}
        with:
          name: e2e-artifacts
          path: |
            test-results/
            reports/
```

- 被測應用需先啟動:Python 版沒有 Node 版的 `webServer` 設定,請在 CI 步驟或 session fixture 中啟動服務。
- 使用 Docker 時,官方映像版本需與安裝的 Playwright 版本相符。
- 機密只放 CI Secrets;artifact 設定存取權限與保留天數。

---

## 20. Python 與 Node 版對照

| 能力 | Python(pytest-playwright) | Node(@playwright/test) |
|---|---|---|
| 設定檔 | `pytest.ini` + `conftest.py` | `playwright.config.ts` |
| 跨瀏覽器 | `--browser` 重複指定 | `projects` |
| 內建報告器 | 無,用 pytest 外掛 | html / junit / list 等 |
| 啟動被測服務 | 自行處理 | `webServer` |
| `expect.poll`、軟斷言、快照 | 不確定/偏少(以版本文件為準) | 內建 |
| UI Mode | 無 | 有 |
| Trace、codegen、Inspector | 有 | 有 |

```ts
// playwright.config.ts(概念示意,細節以安裝版本為準)
import { defineConfig, devices } from '@playwright/test';
export default defineConfig({
  retries: process.env.CI ? 1 : 0,
  reporter: [['html'], ['junit', { outputFile: 'reports/junit.xml' }]],
  use: { baseURL: 'http://localhost:3000', trace: 'retain-on-failure' },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'mobile-safari', use: { ...devices['iPhone 13'] } },
  ],
  webServer: { command: 'npm run dev', url: 'http://localhost:3000' },
});
```

---

## 21. 評估方法與結果(針對原始指引)

| 評估維度 | 判定標準 | 原指引判定 | 本版改善措施 |
|---|---|---|---|
| 正確性 | API、參數、行為與 Python 版一致 | 可能不正確 3 處(`expect.poll`、`browser.new_context`、`.gitignore`) | 第 3.1、5、8、13.5 章重寫 |
| 場景完整性 | 涵蓋 E2E、跨瀏覽器、行動、表單、API、登入權限、資料、CI、除錯、報告、維護 | 部分符合:E2E、資料、除錯強;其餘缺漏 | 新增第 2、5、8、9、14、16、18、19 章 |
| 可操作性 | 有可複製的指令、設定、程式碼 | 部分符合:僅兩段程式碼 | 補 conftest、登入、API、診斷、執行腳本 |
| 易懂性與前提 | 說明版本、fixture 作用域、`base_url` | 不足 | 新增第 0、1、6 章 |
| 結構與精簡 | 無重複、章節合理 | 部分符合(`worker_id`、`expect_response` 重複) | 各合併為一處(第 11、3.1 章) |
| 時效與版本 | 標明版本相依 | 不足 | 第 0.1 章與全文「版本相依/需實測」標示 |
| 範圍界定 | 區分原生與外部工具、Python 與 Node | 部分符合 | 第 0.2、0.3、20 章 |
| 本地留存(新增) | 結果可保存、不被覆蓋、可回溯 | 未涵蓋 | 第 13 章 |

---

## 22. 修訂紀錄(相對於原始 `playwright.md`)

| 類型 | 內容 |
|---|---|
| **新增** | 版本聲明、原生/外部界線、Python/Node 對照;測試組織;跨瀏覽器與響應式;`APIRequestContext`;mock 擴充(fulfill/abort/延遲/HAR);截圖與影片;報告器;本地留存方案(`run_tests.py`、診斷檔、清理);codegen/Inspector 完整用法;維護與 flaky 治理;CI 選用附錄;評估與核對清單 |
| **重寫** | 原 §2.3(移除 `expect.poll`,改 Python 做法);原 §3.2 與 §6(改用 `browser_context_args`);原 §3.1(`.gitignore` 加 `!.env.example`);原 §5.1(補完整 hook 與 fixture,並寫入檔案);原 §5.2(擴充為除錯三件套);原 §6(補完整程式碼) |
| **重新編排** | `worker_id`、`expect_response` 的重複說明各合併為一處;`reruns` 由預設 `addopts` 移到命令列 |
| **降級/移動** | 原 §1.1 的 Vitest/Jest/k6 移為第 2.1 章分層說明;CI 降為第 19 章選用附錄 |
| **保留** | 原 POM 與定位器原則、`ConfirmModal`、`CleanupCoordinator` 與 LIFO 清理、xdist 隔離原則、Trace 排查三步驟(併入 15.3) |
| **無法確認** | 團隊實際使用的版本;原檔是否有未提供的附錄;全文標示「需實測」的行為 |

---

## 23. 完成度核對清單

**環境與結構**
- [ ] 已安裝依賴並鎖定版本(`requirements.txt`)
- [ ] `pytest.ini` 設定 `base_url`、marker、失敗留存預設
- [ ] `.gitignore` 含 `runs/`、`test-results/`、`.auth/`、`.env*`,且保留 `!.env.example`
- [ ] 已用專案版本核對所有「版本相依」項目

**核心功能**
- [ ] 能以 marker、`-k`、參數化選取與組織測試
- [ ] 定位器遵循優先順序,無 `wait_for_timeout`
- [ ] 斷言使用 `expect(...)`,Python `assert` 只用於靜態值
- [ ] 能以 `--browser`、`--device` 跨瀏覽器與模擬裝置;響應式測試可執行
- [ ] fixture 與 POM 串接可執行(`login_page`、`credentials`、`cleanup`)
- [ ] `storage_state` 登入重用可用,並含未登入情境與多角色做法
- [ ] `APIRequestContext` 可建立/清理資料
- [ ] mock、abort、延遲、`expect_response` 已驗證
- [ ] 平行執行(`-n`)資料互不干擾;重試僅在需要時啟用

**本地留存**
- [ ] 已實測預設輸出目錄是否被清空
- [ ] `python run_tests.py` 產生 `runs/<時間戳>/`(含 `report.html`、`junit.xml`、`console.log`、`artifacts/`)
- [ ] 第二次執行沒有覆蓋第一次結果
- [ ] 全保留指令(`--tracing=on --screenshot=on --video=on`)能覆蓋預設
- [ ] 失敗案例產生 `diagnostics.txt`(已確認 `output_path` 可用)
- [ ] 已實測 `-n 2` 時產物不互相覆蓋
- [ ] 已設定 `KEEP` 並測試 `cleanup_runs.py`
- [ ] 歸檔時整個 `runs/<id>/` 一起保存

**除錯**
- [ ] 能用 `codegen --target python-pytest -o` 產生草稿並依清單改寫
- [ ] 能以 `PWDEBUG=1` 與 `page.pause()` 除錯,提交前已移除 `page.pause()`
- [ ] 能以 `playwright show-trace` 並依五步驟定位根因
- [ ] 手動 tracing 未與 pytest 自動 tracing 衝突

**安全與維護**
- [ ] `runs/`、`.auth/`、trace 視同機密,未放入雲端同步資料夾
- [ ] 記錄「重試後才通過」的案例並定期處理
- [ ] 升級 Playwright 前已在獨立分支驗證
- [ ] 範例程式碼已在實際專案至少執行一次
