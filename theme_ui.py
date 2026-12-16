import gradio as gr

# 供 OpenCV 繪圖使用的淺色講義風色票 (RGB 格式)
CHART_PALETTE = {
    "bg": (255, 255, 255),
    "plot_bg": (248, 250, 252),
    "grid": (226, 232, 240),
    "border": (148, 163, 184),
    "text": (15, 23, 42),
    "muted": (100, 116, 139),
    "primary": (37, 99, 235),     # Cobalt Blue
    "accent": (15, 118, 110),     # Teal
    "warn": (217, 119, 6),        # Amber
    "danger": (220, 38, 38),      # Red
    "green": (22, 163, 74),
    "purple": (124, 58, 237),
}

# 現代工程工作台主題：去框線化、柔暖底色、深色畫布舞台
# （light 與 dark token 同步，避免系統深色模式造成字體不清楚）
LECTURE_THEME = gr.themes.Soft(
    primary_hue=gr.themes.colors.blue,
    secondary_hue=gr.themes.colors.slate,
    neutral_hue=gr.themes.colors.slate,
    radius_size=gr.themes.sizes.radius_md,
    spacing_size=gr.themes.sizes.spacing_md,
    font=[gr.themes.GoogleFont("Inter"), "Noto Sans TC", "Microsoft JhengHei", "sans-serif"],
    font_mono=[gr.themes.GoogleFont("JetBrains Mono"), "Consolas", "monospace"],
).set(
    body_background_fill="#F5F6F8",
    body_background_fill_dark="#F5F6F8",
    body_text_color="#111827",
    body_text_color_dark="#111827",
    body_text_color_subdued="#4B5563",
    body_text_color_subdued_dark="#4B5563",
    background_fill_primary="#FFFFFF",
    background_fill_primary_dark="#FFFFFF",
    background_fill_secondary="#F9FAFB",
    background_fill_secondary_dark="#F9FAFB",
    block_background_fill="transparent",
    block_background_fill_dark="transparent",
    block_border_color="transparent",
    block_border_color_dark="transparent",
    block_border_width="0px",
    block_shadow="none",
    block_label_background_fill="#F3F4F6",
    block_label_background_fill_dark="#F3F4F6",
    block_label_text_color="#1F2937",
    block_label_text_color_dark="#1F2937",
    block_title_text_color="#111827",
    block_title_text_color_dark="#111827",
    input_background_fill="#FFFFFF",
    input_background_fill_dark="#FFFFFF",
    input_border_color="#D1D5DB",
    input_border_color_dark="#D1D5DB",
    input_radius="8px",
    button_primary_background_fill="#1D4ED8",
    button_primary_background_fill_dark="#1D4ED8",
    button_primary_background_fill_hover="#1E40AF",
    button_primary_background_fill_hover_dark="#1E40AF",
    button_primary_text_color="#FFFFFF",
    button_primary_text_color_dark="#FFFFFF",
    button_secondary_background_fill="#FFFFFF",
    button_secondary_background_fill_dark="#FFFFFF",
    button_secondary_background_fill_hover="#F3F4F6",
    button_secondary_background_fill_hover_dark="#F3F4F6",
    button_secondary_border_color="#CBD5E1",
    button_secondary_border_color_dark="#CBD5E1",
    button_secondary_text_color="#1E293B",
    button_secondary_text_color_dark="#1E293B",
    border_color_primary="#E5E7EB",
    border_color_primary_dark="#E5E7EB",
    slider_color="#2563EB",
    slider_color_dark="#2563EB",
    table_even_background_fill="#F8FAFC",
    table_even_background_fill_dark="#F8FAFC",
    table_odd_background_fill="#FFFFFF",
    table_odd_background_fill_dark="#FFFFFF",
)

LECTURE_CSS = """
:root, .dark {
    color-scheme: light !important;
    --body-background-fill: #F5F6F8 !important;
    --body-text-color: #111827 !important;
}

.gradio-container {
    max-width: 1520px !important;
    background: #F5F6F8 !important;
    color: #111827 !important;
}

/* 隱藏 Gradio 頁尾與 API 連結（對一般使用者無意義） */
footer, .built-with, .show-api {
    display: none !important;
}

/* 講義風格頁首 + 新手三步驟引導 */
.lecture-header {
    background: #FFFFFF;
    border: 1px solid #E5E7EB;
    border-radius: 14px;
    padding: 16px 22px;
    margin-bottom: 14px;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
    display: flex;
    flex-direction: column;
    gap: 12px;
}
.lecture-header-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 10px;
}
.lecture-title-group h1 {
    margin: 0 !important;
    font-size: 1.55rem !important;
    font-weight: 800 !important;
    color: #0F172A !important;
    letter-spacing: -0.025em;
}
.lecture-subtitle {
    margin: 3px 0 0 0;
    font-size: 0.90rem;
    font-weight: 500;
    color: #475569;
}
.lecture-badge {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 600;
    color: #1E40AF;
    background: #EFF6FF;
    border: 1px solid #DBEAFE;
    padding: 5px 12px;
    border-radius: 999px;
}
.onboarding-steps {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    padding-top: 10px;
    border-top: 1px solid #F1F5F9;
    font-size: 0.83rem;
    color: #334155;
}
.step-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 999px;
    padding: 4px 12px;
    font-weight: 500;
}
.step-num {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 18px;
    height: 18px;
    border-radius: 50%;
    background: #2563EB;
    color: #FFFFFF;
    font-size: 0.72rem;
    font-weight: 700;
}
.step-arrow {
    color: #94A3B8;
    font-weight: 700;
}

/* 極簡導覽側邊欄（無框線 + 選中柔色底塊） */
.sidebar-nav-title {
    font-size: 0.74rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: #64748B;
    margin: 12px 0 6px 6px;
}
.nav-radio .wrap {
    display: flex !important;
    flex-direction: column !important;
    gap: 4px !important;
}
.nav-radio label {
    width: 100% !important;
    padding: 9px 12px !important;
    border: none !important;
    border-radius: 8px !important;
    background: transparent !important;
    color: #334155 !important;
    font-size: 0.88rem !important;
    font-weight: 500 !important;
    box-shadow: none !important;
    white-space: nowrap !important;
    transition: all 0.15s ease;
}
.nav-radio label:hover {
    background: #E2E8F080 !important;
    color: #0F172A !important;
}
.nav-radio label.selected {
    background: #DBEAFE !important;
    color: #1D4ED8 !important;
    font-weight: 700 !important;
}
.nav-radio input[type="radio"] {
    display: none !important;
}

/* 左控右畫布：只留外層大卡片微陰影 + 柔邊框 */
.ctrl-panel, .canvas-panel {
    background: #FFFFFF !important;
    border: 1px solid #E5E7EB !important;
    border-radius: 14px !important;
    padding: 18px !important;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04) !important;
}
.ctrl-panel {
    overflow-x: hidden !important;
}

/* 滑桿保護：避免上限數值被截斷（100 誤讀成 10） */
.ctrl-panel .range-slider,
.ctrl-panel [data-testid="slider"] {
    width: 100% !important;
    overflow: visible !important;
}
.ctrl-panel input[type="number"] {
    min-width: 62px !important;
    padding: 4px 6px !important;
    font-size: 0.84rem !important;
}
.ctrl-panel .head, .ctrl-panel .wrap {
    flex-wrap: wrap !important;
}

/* 畫布聚焦：影像區深色霧面底框（外層與內層容器都要上色，否則留白區仍是白色） */
.canvas-panel [data-testid="image"],
.canvas-panel [data-testid="video"],
.canvas-panel .image-container,
.canvas-panel .video-container {
    background: #18181B !important;
    border-radius: 10px !important;
    border: 1px solid #27272A !important;
    overflow: hidden !important;
}

/* 側邊欄下拉選單：字級略小，避免「標準棋盤格 (Checkerboard)」被截斷 */
aside input[type="text"] {
    font-size: 0.82rem !important;
}

/* 圖片標籤改為獨立上方標題列，不疊在圖上 */
[data-testid="block-label"] {
    position: relative !important;
    display: inline-flex !important;
    margin-bottom: 6px !important;
    border-radius: 6px !important;
    background: #F1F5F9 !important;
    color: #1E293B !important;
    font-size: 0.80rem !important;
    font-weight: 600 !important;
    padding: 3px 10px !important;
    max-width: 100% !important;
    white-space: normal !important;
    line-height: 1.35 !important;
}

/* 按鈕：最小點擊高度 40px、統一圓角 */
button.primary, button.secondary {
    min-height: 40px !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    padding: 8px 16px !important;
    transition: transform 0.1s ease, background 0.15s ease !important;
}
button.secondary {
    border: 1px solid #CBD5E1 !important;
    background: #FFFFFF !important;
}
button.primary:active, button.secondary:active {
    transform: scale(0.98) !important;
}
/* 下拉選單 + 載入按鈕同列底部對齊 */
.align-bottom-row {
    align-items: flex-end !important;
}

/* 分頁籤 */
.tab-nav {
    border-bottom: 1px solid #E5E7EB !important;
    gap: 6px !important;
    margin-bottom: 14px !important;
}
.tab-nav button {
    border: none !important;
    background: transparent !important;
    color: #64748B !important;
    font-weight: 600 !important;
    padding: 8px 14px !important;
    border-radius: 8px 8px 0 0 !important;
}
.tab-nav button:hover {
    color: #0F172A !important;
    background: #F1F5F9 !important;
}
.tab-nav button.selected {
    color: #1D4ED8 !important;
    border-bottom: 2px solid #2563EB !important;
    background: transparent !important;
}

/* Markdown 與表格：數字不換行、容器可橫向捲動 */
.prose {
    overflow-x: auto !important;
}
.prose, .prose p, .prose li, .prose strong, .prose h1, .prose h2, .prose h3, .prose h4 {
    color: #111827 !important;
}
.prose code {
    background: #F1F5F9 !important;
    color: #1E40AF !important;
    border: 1px solid #E2E8F0;
    padding: 2px 6px;
    border-radius: 5px;
    font-size: 0.84em;
    white-space: nowrap !important;
}
.prose table {
    display: block;
    max-width: 100%;
    overflow-x: auto;
    border-collapse: separate;
    border-spacing: 0;
    font-size: 0.85rem;
    margin: 8px 0;
    border: 1px solid #E5E7EB;
    border-radius: 8px;
}
.prose th {
    background: #F8FAFC !important;
    color: #334155 !important;
    font-weight: 700 !important;
    border-bottom: 1px solid #E5E7EB !important;
    padding: 8px 10px !important;
    white-space: nowrap !important;
}
.prose td {
    color: #1F2937 !important;
    border-bottom: 1px solid #F1F5F9 !important;
    padding: 7px 10px !important;
    white-space: nowrap !important;
}
label span, .label-wrap span {
    color: #334155 !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    white-space: normal !important;
}

/* 提示小卡 */
.hint-note {
    font-size: 0.80rem;
    color: #475569;
    background: #F8FAFC;
    border-left: 3px solid #2563EB;
    padding: 6px 10px;
    border-radius: 0 6px 6px 0;
    margin: 4px 0 8px;
}

/* 手機版面：控制欄取消 340px 最小寬度、上下堆疊，避免擠壓與水平捲軸 */
@media (max-width: 768px) {
    .lecture-header {
        padding: 12px 14px;
    }
    .lecture-title-group h1 {
        font-size: 1.25rem !important;
    }
    .lecture-subtitle {
        font-size: 0.82rem;
    }
    .lecture-badge {
        display: none;
    }
    .onboarding-steps {
        font-size: 0.76rem;
        gap: 5px;
    }
    .step-arrow {
        display: none;
    }
    .ctrl-panel, .canvas-panel {
        padding: 12px !important;
        min-width: 0 !important;
        width: 100% !important;
        max-width: 100% !important;
        flex: none !important;
    }
    /* 左控右畫布在手機改上下堆疊，不要擠成兩窄欄 */
    .row:has(> .ctrl-panel),
    .row:has(> .canvas-panel) {
        flex-direction: column !important;
    }
    .tab-nav {
        overflow-x: auto !important;
        flex-wrap: nowrap !important;
        scrollbar-width: none;
    }
    .tab-nav button {
        white-space: nowrap !important;
        padding: 8px 10px !important;
        font-size: 0.85rem !important;
    }
    .prose table {
        font-size: 0.78rem;
    }
    .prose th, .prose td {
        padding: 5px 7px !important;
    }
    button.primary, button.secondary {
        min-height: 44px !important;
    }
    img, video {
        max-width: 100% !important;
    }
}
"""

HEADER_HTML = """
<div class="lecture-header">
  <div class="lecture-header-top">
    <div class="lecture-title-group">
      <h1>VCDemo Studio</h1>
      <p class="lecture-subtitle">數位影像處理、訊號壓縮、視訊編碼與浮水印互動實驗室</p>
    </div>
    <span class="lecture-badge">DIP · VCDEMO · VIDEO · WATERMARK</span>
  </div>
  <div class="onboarding-steps">
    <span class="step-pill"><span class="step-num">1</span>側邊欄或本頁載入／上傳影像</span>
    <span class="step-arrow">→</span>
    <span class="step-pill"><span class="step-num">2</span>調整左側參數（滑桿放開即更新）</span>
    <span class="step-arrow">→</span>
    <span class="step-pill"><span class="step-num">3</span>右側即時對比畫質、指標與匯出報告</span>
  </div>
</div>
"""
