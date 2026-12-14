import inspect
import os
import cv2
import gradio as gr

# 關閉 OpenCV 內部多執行緒池，減少 Linux 容器記憶體碎片化
cv2.setNumThreads(1)

from theme_ui import LECTURE_THEME, LECTURE_CSS, HEADER_HTML
from core_utils import SAMPLE_IMAGE_CHOICES, normalize_rgb, generate_sample_image
from mod_tab01_spatial import build_tab01
from mod_tab02_freq import build_tab02
from mod_tab03_quant import build_tab03
from mod_tab04_transform import build_tab04
from mod_tab05_wavelet import build_tab05
from mod_tab06_video import build_tab06_video
from mod_tab07_entropy_wm import build_tab07_entropy_rd, build_tab08_watermark

# 精簡字數避免側邊欄斷行；模組 08 統一稱為「數位與可見浮水印」
NAV_ITEMS = [
    "01 影像處理與點運算",
    "02 頻譜、濾波與次取樣",
    "03 量化、LBG 與 DPCM",
    "04 轉換編碼、KLT 與 JPEG",
    "05 小波與次頻帶編碼",
    "06 視訊壓縮與動態估測",
    "07 熵編碼與 R-D 曲線",
    "08 數位與可見浮水印",
]

_INIT_SAMPLE = generate_sample_image("綜合測試圖")


def _safe_build(builder, shared_state, init_img):
    """相容不同簽名的模組建置函式，並收集需自動同步共用圖的輸入元件。

    - 兩個參數：builder(shared_state, init_img)，回傳輸入圖元件清單
    - 一個參數：builder(shared_state)（舊版模組）
    - 零個參數：builder()（例如視訊模組，不吃共用圖）
    """
    params = inspect.signature(builder).parameters
    if len(params) >= 2:
        res = builder(shared_state, init_img)
    elif len(params) == 1:
        res = builder(shared_state)
    else:
        res = builder()
    return res if isinstance(res, list) else []


with gr.Blocks(title="VCDemo Studio") as demo:
    # 跨分頁共用的全域影像狀態
    shared_img_state = gr.State(_INIT_SAMPLE)
    # 各模組回傳的輸入圖元件，共用圖變更時自動同步至所有分頁
    sync_image_targets = []

    # ==================== 左側講義風導覽側邊欄 ====================
    with gr.Sidebar(open=True, width=285):
        gr.HTML('<div class="sidebar-nav-title">實驗模組導覽</div>')
        nav_radio = gr.Radio(
            choices=NAV_ITEMS,
            value=NAV_ITEMS[0],
            show_label=False,
            elem_classes=["nav-radio"],
        )

        gr.HTML('<div class="sidebar-nav-title" style="margin-top:16px;">全域共用測試影像</div>')
        sidebar_preview = gr.Image(
            value=_INIT_SAMPLE,
            label="目前共用圖（上傳後自動同步各模組）",
            type="numpy",
            height=155,
        )
        sidebar_sample_dd = gr.Dropdown(
            choices=SAMPLE_IMAGE_CHOICES,
            value=SAMPLE_IMAGE_CHOICES[0],
            show_label=False,
        )
        sidebar_load_btn = gr.Button("套用此測試圖至所有模組", variant="primary")
        gr.Markdown("切換或上傳共用圖後，會**自動帶入**各實驗模組，無需重複點擊。")

    # ==================== 主工作區 ====================
    gr.HTML(HEADER_HTML)

    with gr.Group(visible=True) as page_01:
        sync_image_targets.extend(_safe_build(build_tab01, shared_img_state, _INIT_SAMPLE))

    with gr.Group(visible=False) as page_02:
        sync_image_targets.extend(_safe_build(build_tab02, shared_img_state, _INIT_SAMPLE))

    with gr.Group(visible=False) as page_03:
        sync_image_targets.extend(_safe_build(build_tab03, shared_img_state, _INIT_SAMPLE))

    with gr.Group(visible=False) as page_04:
        sync_image_targets.extend(_safe_build(build_tab04, shared_img_state, _INIT_SAMPLE))

    with gr.Group(visible=False) as page_05:
        sync_image_targets.extend(_safe_build(build_tab05, shared_img_state, _INIT_SAMPLE))

    with gr.Group(visible=False) as page_06:
        _safe_build(build_tab06_video, shared_img_state, _INIT_SAMPLE)

    with gr.Group(visible=False) as page_07:
        sync_image_targets.extend(_safe_build(build_tab07_entropy_rd, shared_img_state, _INIT_SAMPLE))

    with gr.Group(visible=False) as page_08:
        sync_image_targets.extend(_safe_build(build_tab08_watermark, shared_img_state, _INIT_SAMPLE))

    all_pages = [page_01, page_02, page_03, page_04, page_05, page_06, page_07, page_08]

    def switch_module(selected):
        return [gr.update(visible=(selected == name)) for name in NAV_ITEMS]

    nav_radio.change(fn=switch_module, inputs=[nav_radio], outputs=all_pages)

    # 側邊欄與全域狀態同步：共用圖一變更，自動帶入所有模組輸入圖
    def sync_all_views(img):
        if img is None:
            return [gr.update()] * (1 + len(sync_image_targets))
        return [img] * (1 + len(sync_image_targets))

    def on_sidebar_sample(name):
        img = generate_sample_image(name)
        gr.Info(f"已切換共用測試圖「{name}」並同步至各模組")
        return img

    def on_sidebar_upload(img):
        if img is None:
            return gr.update()
        gr.Info("已上傳自訂共用圖並同步至各模組")
        return normalize_rgb(img)

    sidebar_load_btn.click(
        fn=on_sidebar_sample,
        inputs=[sidebar_sample_dd],
        outputs=[shared_img_state],
    )
    sidebar_preview.upload(
        fn=on_sidebar_upload,
        inputs=[sidebar_preview],
        outputs=[shared_img_state],
    )
    shared_img_state.change(
        fn=sync_all_views,
        inputs=[shared_img_state],
        outputs=[sidebar_preview] + sync_image_targets,
    )


if __name__ == "__main__":
    # 用 FastAPI + uvicorn 掛載，而非 demo.launch()：
    # launch() 啟動時會對 localhost 發 HEAD 請求做 3 秒逾時的可用性檢查，
    # 在 Render 免費方案的慢速 CPU 上首次回應常超過 3 秒，
    # 會誤判「localhost is not accessible」而讓整個服務啟動失敗。
    # mount_gradio_app 是 Gradio 官方建議的正式部署方式，沒有這道檢查。
    import uvicorn
    from fastapi import FastAPI

    port = int(os.environ.get("PORT", 7860))
    demo.queue(default_concurrency_limit=1, max_size=4)
    fastapi_app = gr.mount_gradio_app(
        FastAPI(),
        demo,
        path="/",
        theme=LECTURE_THEME,
        css=LECTURE_CSS,
        max_file_size="6mb",
        footer_links=[],
    )
    uvicorn.run(fastapi_app, host="0.0.0.0", port=port)
