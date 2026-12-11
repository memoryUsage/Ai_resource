# Nano Banana 圖像提示詞優化報告｜現代風格三版人物形象

| 項目 | 內容 |
|---|---|
| 報告用途 | Nano Banana（Gemini 原生圖像生成）專用 Prompt 定稿與操作指南 |
| 涵蓋版本 | 版本一（都市極簡 × 切爾西短靴）／版本二（未來輕機能）／版本三（暗黑正裝剪裁） |
| 核心調整 | 由 Tag-soup ＋ 負向詞清單，重構為「6 段式自然語言創意總監簡報」＋「多輪鎖定換裝流程」 |

---

## 一、優化摘要與更新重點

原版提示詞採用 Stable Diffusion / Midjourney 慣用的逗號關鍵字堆疊與獨立 `Negative Prompt` 區塊。針對 **Nano Banana** 具備語意推理與多輪編輯能力的特性，本次更新進行了以下五項結構性調整：

| 調整項目 | 更新前（原版問題） | 更新後（Nano Banana 優化） |
|---|---|---|
| **提示詞結構** | 長句逗號關鍵字堆疊（Tag-soup） | 改為 6 段式完整自然語言（畫幅媒材 → 角色神態 → 騰空動作 → 服裝鞋款 → 光影環境 → 潔淨約束） |
| **排除條件寫法** | 獨立 Negative Prompt 清單，含 `sword, katana, blade, hanfu` | 移除獨立負向欄與高觸發詞彙，改用「正面肯定描寫（空手／現代剪裁）」搭配句末簡潔 `Constraints` |
| **規格補全** | 骨架提到的 `1:3 頭身比` 與 `冷灰藍：暖金 ≈ 7:3` 未寫入英文 Prompt | 明確補入 `1:3 head-to-body proportions` 與 `70% cool grey-blue / 30% warm golden rim light` |
| **環境與風格詞** | 僅寫 `dust haze near the ground` 與 `Pixar-like`，易飄向古風或合家歡笑臉 | 補入「遠景柔焦現代都市屋頂」環境錨點，並改用 `high-end stylized 3D CGI character render` |
| **三版生成策略** | 三組獨立抽卡，臉部與動態容易走鐘 | 新增「版本一定型 → 接續對話換裝」指令，鎖定五官、比例、姿勢與光影一致性 |

---

## 二、共用骨架規格（三版鎖定不動項）

- **比例與質感**：Q 版 `1:3` 頭身比、平滑啞光瓷感肌膚（帶細微次表面散射）、低飽和、淺景深、輕微柔光（soft bloom）與細緻底片顆粒。
- **五官與神態**：超大杏仁狀深色眼、上揚劍眉、小巧鼻樑、雙唇緊抿不笑、直視鏡頭，呈現冷冽英氣。
- **髮型與動勢**：高馬尾配輕薄劉海、粗束狀髮絲隨強風橫向飄散；騰空對角線跳躍最高點（一膝高抬、一腿下伸），衣擺向兩側大幅外擴翻飛。
- **手部動作**：雙手完全空無一物（前臂向前推掌張開、後臂向後緊握成拳）。
- **構圖與光影**：`9:16` 豎幅、主體略高於中心並填滿畫面、低機位仰視；左上冷灰藍陰天（約 70%）對比右下低位黃金時刻暖邊光（約 30%）。
- **鞋款統一**：三版皆設定為黑色切爾西短靴，僅依服裝風格微調材質與鞋楦（極簡＝啞光低方跟／未來＝無縫輕量雕塑底／正裝＝亮面尖頭）。

---

## 三、更新後 Prompt Statement 定稿

### 版本一｜都市極簡風 × 切爾西短靴（主版／建議優先出圖）

```text
Create a vertical 9:16 full-body, high-end stylized 3D CGI character render of a valiant chibi heroine frozen at the apex of an airborne leap, positioned slightly above center and filling the frame. She has stylized 1:3 head-to-body proportions, smooth matte porcelain-like skin with subtle subsurface scattering, oversized almond-shaped dark eyes gazing straight into the camera, sharp upward-slanting eyebrows, a small nose, and firmly pressed, unsmiling lips projecting a cool, commanding presence. Her glossy black hair is tied in a high ponytail with wispy bangs, with thick sculpted hair strands streaming sideways in strong wind.

She is captured in a dynamic diagonal mid-air pose: one knee is driven high while the other leg extends cleanly downward. Both of her hands are completely bare and empty—her front arm thrusts forward toward the viewer with an open palm, and her rear arm pulls back in a tightly clenched fist.

She wears a modern minimalist urban outfit: an unadorned matte black wool mid-length coat with sharp straight tailoring and a single concealed front closure, layered over a fitted black turtleneck and straight-leg black trousers. The coat panels flare wide outward mid-motion, and the subtle matte wool weave catches light along the folds so the dark layers remain clearly separated. On her feet are matte black leather Chelsea ankle boots with classic elastic side gussets and a low stacked block heel.

Shot from a dramatic low-angle perspective looking up against an overcast, cool muted grey-blue sky in the upper left and faint, heavily out-of-focus modern city rooftops with light dust haze far below. Strong golden-hour backlight from the lower right wraps warm amber rim light around her hair, cheekbones, and flaring coat edges, balancing the palette at roughly 70% cool grey-blue atmosphere and 30% warm golden highlights. Render with low overall saturation, shallow cinematic depth of field, soft bloom, and faint organic film grain.

Constraints: Keep the outfit strictly minimal with zero logos, pockets, straps, buckles, or embroidery. Both hands must remain completely empty with natural fingers and no props or weapons. Pure full-bleed artwork with no text, watermarks, or phone UI overlays.
```

---

### 版本二｜未來輕機能風（Neo-Future Light Tech）

```text
Create a vertical 9:16 full-body, high-end stylized 3D CGI character render of a valiant chibi heroine frozen at the apex of an airborne leap, positioned slightly above center and filling the frame. She has stylized 1:3 head-to-body proportions, smooth matte porcelain-like skin with subtle subsurface scattering, oversized almond-shaped dark eyes gazing straight into the camera, sharp upward-slanting eyebrows, a small nose, and firmly pressed, unsmiling lips projecting a cool, commanding presence. Her glossy black hair is tied in a high ponytail with wispy bangs, with thick sculpted hair strands streaming sideways in strong wind.

She is captured in a dynamic diagonal mid-air pose: one knee is driven high while the other leg extends cleanly downward. Both of her hands are completely bare and empty—her front arm thrusts forward toward the viewer with an open palm, and her rear arm pulls back in a tightly clenched fist.

She wears a sleek, futuristic lightweight tech uniform: a matte black seamless shell jacket with fine tonal panel seams, an asymmetrical cropped over-panel with a floating hem, slim tapered black trousers, and minimal dark graphite fasteners. Exactly one thin, subtle cool-white luminous piping line traces the lapel and hem as a restrained accent without overpowering the warm lighting. The outer panels flare wide outward mid-motion. On her feet are matte black seamless Chelsea ankle boots featuring a sculpted, lightweight modern sole.

Shot from a dramatic low-angle perspective looking up against an overcast, cool muted grey-blue sky in the upper left and faint, heavily out-of-focus modern city rooftops with light dust haze far below. Strong golden-hour backlight from the lower right wraps warm amber rim light around her hair, cheekbones, and flaring coat edges, keeping the palette dominated by roughly 70% cool grey-blue atmosphere and 30% warm golden rim highlights. Render with low overall saturation, shallow cinematic depth of field, soft bloom, and faint organic film grain.

Constraints: Keep the silhouette sleek and lightweight with no bulky armor, heavy mecha parts, neon clutter, or props. Only a single thin cool-white piping line is allowed. Both hands must remain completely empty with natural fingers. Pure full-bleed artwork with no text, watermarks, or UI overlays.
```

---

### 版本三｜暗黑正裝剪裁風（Dark Tailored）

```text
Create a vertical 9:16 full-body, high-end stylized 3D CGI character render of a valiant chibi heroine frozen at the apex of an airborne leap, positioned slightly above center and filling the frame. She has stylized 1:3 head-to-body proportions, smooth matte porcelain-like skin with subtle subsurface scattering, oversized almond-shaped dark eyes gazing straight into the camera, sharp upward-slanting eyebrows, a small nose, and firmly pressed, unsmiling lips projecting a cool, commanding presence. Her glossy black hair is tied in a high ponytail with wispy bangs, with thick sculpted hair strands streaming sideways in strong wind.

She is captured in a dynamic diagonal mid-air pose: one knee is driven high while the other leg extends cleanly downward. Both of her hands are completely bare and empty—her front arm thrusts forward toward the viewer with an open palm, and her rear arm pulls back in a tightly clenched fist.

She wears modern dark tailored formalwear: a sharply constructed black longline blazer-coat crafted from heavy matte wool with natural drape, featuring a nipped waist, peaked lapels, a single-breasted front, and crisp architectural shoulders, layered over a black high-neck shirt and tailored straight trousers with sharp front creases. One thin silver-toned lapel chain serves as the sole metallic ornament. The long coat panels flare wide outward mid-motion. On her feet are polished black leather pointed-toe Chelsea ankle boots.

Shot from a dramatic low-angle perspective looking up against an overcast, cool muted grey-blue sky in the upper left and faint, heavily out-of-focus modern city rooftops with light dust haze far below. Strong golden-hour backlight from the lower right wraps warm amber rim light around her hair, cheekbones, and flaring coat edges, balancing the palette at roughly 70% cool grey-blue atmosphere and 30% warm golden highlights. Render with low overall saturation, shallow cinematic depth of field, soft bloom, and faint organic film grain.

Constraints: Keep the outfit strictly tailored contemporary menswear-inspired womenswear—avoid tuxedo bowties, evening gowns, vintage ornamentation, or casual streetwear. Both hands must remain completely empty with natural fingers. Pure full-bleed artwork with no text, watermarks, or UI overlays.
```

---

## 四、Nano Banana 推薦工作流：多輪鎖定換裝

> [!TIP]
> **實戰建議**：不要把三個版本分開當成三次獨立抽卡。先用「版本一」生出神態、動作、1:3 比例都滿意的主圖後，在**同一個對話視窗**直接貼入以下接續指令，即可高機率鎖死五官與構圖完成換裝。

### 1. 版本一 → 版本二（接續換裝指令）
```text
Keep the exact same character, facial expression, 1:3 chibi proportions, airborne diagonal pose, empty hands, camera angle, background, and 70:30 cool-warm lighting from the previous image. Only change her outfit and boots into a futuristic lightweight tech uniform: replace the wool coat with a matte black seamless shell jacket featuring fine tonal panel seams, an asymmetrical cropped over-panel flaring outward mid-motion, slim tapered black trousers, minimal graphite fasteners, and exactly one thin cool-white luminous piping line tracing the lapel and hem. Replace her shoes with matte black seamless Chelsea ankle boots with a sculpted lightweight sole. Keep the warm golden rim light dominant over the cool-white accent.
```

### 2. 版本一 → 版本三（接續換裝指令）
```text
Keep the exact same character, facial expression, 1:3 chibi proportions, airborne diagonal pose, empty hands, camera angle, background, and 70:30 cool-warm lighting from the previous image. Only change her outfit and boots into modern dark tailored formalwear: replace the minimalist coat with a sharply constructed heavy matte black wool longline blazer-coat with a nipped waist, peaked lapels, single-breasted front, crisp architectural shoulders, and flaring lower coat panels, worn over a black high-neck shirt and tailored straight trousers with sharp front creases, accented by just one thin silver-toned lapel chain. Replace her shoes with polished black leather pointed-toe Chelsea ankle boots.
```

### 3. 場景替換指令：切換為「都市夜幕藍調（Blue Hour）」
```text
Keep the character, pose, and outfit completely unchanged, and shift the background to a modern urban rooftop at blue hour with soft out-of-focus cool blue city lights in the distance, while keeping the single warm amber rim light hitting her edges from the lower right.
```

---

## 五、注意事項與除錯指南（Precautions & Troubleshooting）

### 1. 操作前必看注意事項
> [!WARNING]
> **切勿將原版 Negative Prompt 整段貼進 Nano Banana**：Nano Banana 沒有獨立的負向權重框，直接貼入 `sword, katana, blade, hanfu, wifi icon` 等關鍵字，會提高模型聯想並畫出這些物件的機率。

- **畫幅設定雙重保險**：若使用的 Nano Banana 介面或 API 提供 `aspect_ratio` 參數，請務必直接選擇 **`9:16`**，搭配提示詞開頭的 `vertical 9:16` 雙重鎖定。
- **單次只改一個維度**：進行接續編修時，每次對話只修改一個面向（例如：先改服裝，確認沒問題再改背景），避免同時要求改姿勢、改衣服又改光影導致條件互相覆蓋。
- **版本二冷白發光線的風險控制**：若模型把冷白線畫得太亮或變成多條霓虹燈，請立刻在下一輪補一句 `Reduce the cool-white piping to a single ultra-thin subtle line and restore the warm golden rim light dominance.`。

### 2. 常見瑕疵與「單步救圖話術」

| 常見生成問題 | 接續對話微調指令（直接貼上即可） |
|---|---|
| **黑色大衣暗部糊成一團** | `Keep everything unchanged, but slightly enhance the subtle woven wool texture and increase the warm amber rim-light separation along the folds of her black coat so the silhouette stays crisp against the shadows.` |
| **表情偏柔和或微微笑** | `Keep the exact outfit and lighting, but make her expression strictly unsmiling with firmly pressed lips and sharper upward-slanting eyebrows.` |
| **衣擺不夠飄逸、像普通站姿** | `Keep the character and outfit unchanged, but exaggerate the outward flare of her lower coat panels and raise the front knee slightly higher to emphasize her mid-air leap.` |
| **手部多指或誤握物品** | `Keep everything else identical, but fix both hands so they are completely empty with five natural fingers—front palm open, rear hand in a tight fist.` |

---

## 六、使用邊界說明

- 本報告為依據 Nano Banana（Gemini 原生生圖架構）之提示詞規範與多輪編輯特性所做的語意重構與操作整理。
- 本次作業**僅產出提示詞與工作流報告，未實際呼叫生圖模型進行出圖測試**，實際生成表現仍需依你使用的 Nano Banana 版本與介面參數實測微調。
