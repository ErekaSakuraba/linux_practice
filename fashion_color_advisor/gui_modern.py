import customtkinter as ctk
import cv2
from matplotlib.cbook import pts_to_midstep
from numpy import average, test
from color_analyzer import analyze_color, color_samples, recommendations
from camera_test import capture_image
from PIL import Image, ImageTk
from tkinter import filedialog

def bgr_to_hex(bgr):
    blue, green, red = bgr
    return f"#{red:02X}{green:02X}{blue:02X}"

# 現在表示している元画像
current_image = None

# マウス選択用の変数
start_x = None
start_y = None
selection_rect = None
display_scale = 1.0

def display_image(image):
    global current_image
    global display_width, display_height
    global image_offset_x, image_offset_y
    global display_scale_x, display_scale_y

    
    current_image = image.copy()

    # OpenCVのBGR画像をRGBに変換
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Pillow形式に変換
    pil_image = Image.fromarray(rgb_image)

    # 表示サイズを調整
    pil_image.thumbnail((380, 230))

    # 表示画像のサイズを保存
    display_width, display_height = pil_image.size

    # Canvas内で画像が表示される位置を計算
    image_offset_x = (380 - display_width) / 2
    image_offset_y = (230 - display_height) / 2

    # 元画像と表示画像の倍率を保存
    display_scale_x = image.shape[1] / display_width
    display_scale_y = image.shape[0] / display_height

    # Tkinter用の画像に変換
    photo = ImageTk.PhotoImage(pil_image)

    # Canvasをクリア
    image_canvas.delete("all")

    # 画像をCanvasの中央に表示
    image_canvas.create_image(
        190, 115,
        image=photo,
        anchor="center"
    )

    # 画像オブジェクトを保持
    image_canvas.image = photo

# マウスを押したとき
def on_mouse_down(event):
    global start_x, start_y, selection_rect

    start_x = event.x
    start_y = event.y

    # 前の選択枠を削除
    if selection_rect is not None:
        image_canvas.delete(selection_rect)
        selection_rect = None

# マウスを動かしているとき
def on_mouse_drag(event):
    global selection_rect

    if start_x is None or start_y is None:
        return

    # 前の四角形を削除
    if selection_rect is not None:
        image_canvas.delete(selection_rect)

    # 新しい四角形を描画
    selection_rect = image_canvas.create_rectangle(
        start_x,
        start_y,
        event.x,
        event.y,
        outline="#78966B",
        width=3
    )

# マウスを離したとき
def on_mouse_up(event):
    global selected_area

    if start_x is None or start_y is None:
        return

    # Canvas上の選択範囲を整理
    x1 = min(start_x, event.x)
    y1 = min(start_y, event.y)
    x2 = max(start_x, event.x)
    y2 = max(start_y, event.y)

    # 画像の表示範囲内に座標を収める
    x1 = max(x1, image_offset_x)
    y1 = max(y1, image_offset_y)
    x2 = min(x2, image_offset_x + display_width)
    y2 = min(y2, image_offset_y + display_height)

    # 選択範囲が画像の外だった場合
    if x1 >= x2 or y1 >= y2:
        print("画像の範囲内を選択してください")
        selected_area = None
        return

    # Canvas上の座標を画像上の座標に変換
    x1 = int((x1 - image_offset_x) * display_scale_x)
    y1 = int((y1 - image_offset_y) * display_scale_y)
    x2 = int((x2 - image_offset_x) * display_scale_x)
    y2 = int((y2 - image_offset_y) * display_scale_y)

    selected_area = (x1, y1, x2, y2)

    print("元画像の選択範囲：", selected_area)

def crop_selected_image():
    if current_image is None:
        print("画像が読み込まれていません")
        return

    if selected_area is None:
        print("分析する範囲を選択してください")
        return

    x1, y1, x2, y2 = selected_area

    # 元画像から選択範囲を切り出す
    cropped_image = current_image[y1:y2, x1:x2]

    print("元画像のサイズ：", current_image.shape)
    print("切り出した画像のサイズ：", cropped_image.shape)

    if cropped_image.size == 0:
        print("選択範囲が小さすぎます")
        return

    # 選択範囲だけを色分析
    show_analysis_result(cropped_image)


def start_camera():
    image = capture_image()

    if image is None:
        return

    display_image(image)

def show_analysis_result(image):
    # 画像の色を分析
    color_name, average_color, hsv_color = analyze_color(image)

    # 分析結果をGUIに表示
    result_color.configure(
    text=f"カラー：{color_name}"
    )

    result_detail.configure(
        text=f"BGR：{average_color} / HSV：{hsv_color}"
    )

    # おすすめカラーを取得
    swatch_colors = update_recommendations(color_name)

    # 古い見本を削除
    for widget in swatch_frame.winfo_children():
        widget.destroy()

    # 新しい色見本を表示
    for color_name, color_code in swatch_colors:
        swatch_item = ctk.CTkFrame(
            swatch_frame,
            fg_color="transparent"
        )
        swatch_item.pack(side="left", padx=8)

        swatch = ctk.CTkFrame(
            swatch_item,
            width=40,
            height=40,
            fg_color=color_code,
            corner_radius=8,
            border_width=1,
            border_color="#E5E8DD"
        )
        swatch.pack()
        swatch.pack_propagate(False)

        color_label = ctk.CTkLabel(
            swatch_item,
            text=color_name,
            font=("Meiryo", 11),
            text_color="#4D5947"
        )
        color_label.pack(pady=5)

def load_image():
    file_path = filedialog.askopenfilename(
        filetypes=[
            ("画像ファイル", "*.png *.jpg *.jpeg *.bmp")
        ]
    )
    if not file_path:
        return
    
    image = cv2.imread(file_path)
    
    if image is None:
        print("画像を読み込めませんでした")
        return

    display_image(image)


# アプリ全体のテーマ
ctk.set_appearance_mode("light")

# カラーテーマ
ctk.set_default_color_theme("green")

# ウィンドウ作成
root = ctk.CTk()
root.title("Fashion Color Advisor")
root.geometry("700x650")
root.configure(fg_color="#FAFAF4")

# スクロール可能なエリア
scroll_frame = ctk.CTkScrollableFrame(
    root,
    fg_color="#FAFAF4",
    scrollbar_button_color="#78966B",
    scrollbar_button_hover_color="#5F7D54"
)
scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)

# メインタイトル
title_label = ctk.CTkLabel(
    scroll_frame,
    text="Fashion Color Advisor",
    font=("Meiryo", 26, "bold"),
    text_color="#4D5947"
)
title_label.pack(pady=30)

accent_line = ctk.CTkFrame(
    scroll_frame,
    width=250,
    height=4,
    fg_color="#F3E7A5",
    corner_radius=10
)
accent_line.pack(pady=5)

# 説明文
description_label = ctk.CTkLabel(
    scroll_frame,
    text="あなたの服に合うカラーを見つけましょう",
    font=("Meiryo", 14),
    text_color="#78836F"
)
description_label.pack(pady=10)

# 撮影画像の表示エリア
image_frame = ctk.CTkFrame(
    scroll_frame,
    width=400,
    height=250,
    fg_color="#FFFFFF",
    corner_radius=15,
    border_width=1,
    border_color="#E5E8DD"
)
image_frame.pack(padx=40, pady=10)

# 画像表示用Canvas
image_canvas = ctk.CTkCanvas(
    image_frame,
    width=380,
    height=230,
    bg="#FFFFFF",
    highlightthickness=0
)
image_canvas.pack(expand=True, fill="both", padx=10, pady=10)

image_canvas.bind("<Button-1>", on_mouse_down)
image_canvas.bind("<B1-Motion>", on_mouse_drag)
image_canvas.bind("<ButtonRelease-1>", on_mouse_up)

# メインボタンを横並びにするフレーム
button_frame = ctk.CTkFrame(
    scroll_frame,
    fg_color="transparent"
)
button_frame.pack(pady=30)

# カメラ起動ボタン
camera_button = ctk.CTkButton(
    button_frame,
    text="カメラを起動する",
    fg_color="#78966B",
    hover_color="#5F7D54",
    text_color="#FFFFFF",
    width=200,
    height=45,
    command=start_camera,
)
camera_button.pack(side="left",padx=8)

# 画像読み込みボタン
load_button = ctk.CTkButton(
    button_frame,
    text="画像を読み込む",
    fg_color="#78966B",
    hover_color="#5F7D54",
    text_color="#FFFFFF",
    width=200,
    height=45,
    command=load_image,
)
load_button.pack(side="left",padx=8)

# 選択範囲の分析ボタン
analyze_button = ctk.CTkButton(
    scroll_frame,
    text="この範囲を分析する",
    fg_color="#F3E7A5",
    hover_color="#E8D98B",
    text_color="#4D5947",
    width=250,
    height=45,
    command=crop_selected_image
)
analyze_button.pack(pady=10)

# 分析結果を表示するカード
result_frame = ctk.CTkFrame(
    scroll_frame,
    width=560,
    fg_color="#FFFFFF",
    corner_radius=20,
    border_width=1,
    border_color="#E5E8DD"
)
result_frame.pack(padx=40, pady=10, fill="x")

result_title = ctk.CTkLabel(
    result_frame,
    text="分析結果",
    font=("Meiryo", 18, "bold"),
    text_color="#4D5947"
)
result_title.pack(anchor="w", padx=25, pady=(20, 10))

result_color = ctk.CTkLabel(
    result_frame,
    text="カラー：未分析",
    font=("Meiryo", 16, "bold"),
    text_color="#4D5947",
)
result_color.pack(anchor="w", padx=25, pady=10)

result_detail = ctk.CTkLabel(
    result_frame,
    text="BGR：-  /  HSV：-",
    font=("Meiryo", 12),
    text_color="#78836F",
)
result_detail.pack(anchor="w", padx=25, pady=5)

recommend_title = ctk.CTkLabel(
    result_frame,
    text="おすすめカラー",
    font=("Meiryo", 14, "bold"),
    text_color ="#4D5947"
)
recommend_title.pack(anchor="w", padx=25, pady=(15, 5))

recommend_label = ctk.CTkLabel(
    result_frame,
    text="分析すると、おすすめカラーが表示されます",
    font=("Meiryo", 12),
    text_color="#78836F"
)
recommend_label.pack(anchor="w", padx=25, pady=5)

# おすすめカラーの色見本を並べるエリア
swatch_frame = ctk.CTkFrame(
    result_frame,
    fg_color="transparent"
)
swatch_frame.pack(anchor="w", padx=25, pady=(5, 20))



# 色見本用のデータを作成
# おすすめカラーを取得する関数
def update_recommendations(color_name):
    recommend_colors = recommendations.get(color_name, [])

    swatch_colors = [
        (name, bgr_to_hex(color_samples[name]))
        for name in recommend_colors
        if name in color_samples
    ]

    return swatch_colors


# 関数を実行
swatch_colors = update_recommendations("グレー")

root.bind("<Return>", lambda event: crop_selected_image())
root.mainloop()