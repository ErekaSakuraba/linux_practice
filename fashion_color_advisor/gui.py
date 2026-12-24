import tkinter as tk
import cv2
from camera_test import capture_image
from color_analyzer import analyze_color, recommendations, color_samples


def on_click():
    # カメラ画像を取得
    image = capture_image()

    #画像が読み込めたか確認
    if image is None:
        print("画像を読み込めませんでした")
        return
    
    print("画像を読み込みました")
    print("画像サイズ：", image.shape)

    # 服の範囲をマウスで選択
    roi = cv2.selectROI(
        "服の範囲を選択",
        image,
        showCrosshair=True
    )

    # 選択範囲を取得
    x, y, w, h = roi

    # 選択範囲を切り抜く
    if w == 0 or h == 0:
        print("範囲が選択されませんでした")
        return
    
    clothing = image[y:y+h, x:x+w]

    # 色分析
    color_name, average_color, hsv_color = analyze_color(clothing)

    recommended_colors = recommendations.get(color_name, [])

    for widget in sample_frame.winfo_children():
        widget.destroy()

    for color in recommended_colors:
        bgr = color_samples[color]
        rgb = (bgr[2], bgr[1],bgr[0])
        if color in ["黒","ネイビー","紫","ブラウン"]:
            text_color = "white"
        else:
            text_color = "black"
        color_box = tk.Label(
            sample_frame,
            text=color,
            bg="#%02x%02x%02x" % rgb,
            fg=text_color,
            width=10,
            height=2
        )
        color_box.pack(side="left", padx=5)
    
    recommend_label.config(
    text=f"おすすめカラー：{'、'.join(recommended_colors)}"
    )


    print("判定した服の色：", color_name)
    print("代表BGR値：", average_color)
    print("代表HSV値：", hsv_color)

    result_label.config(text=f"判定した服の色：{color_name}")
    value_label.config(
    text=f"BGR：{average_color}\nHSV：{hsv_color}"
    )
    

root = tk.Tk()
root.title("Fshion Color Advisor")
root.geometry("600x500")

btn = tk.Button(
    root, 
    text="カメラを起動する", 
    command=on_click, 
    width=20, 
    height=2
)
btn.pack(padx=20, pady=20)

result_label = tk.Label(
    root,
    text="ここに分析結果が表示されます",
    font=("Meiryo", 14)
)
result_label.pack(pady=20)

value_label = tk.Label(
    root,
    text="ここに色の数値を表示",
    font=("Meiryo", 11)
)
value_label.pack(pady=10)

recommend_label = tk.Label(
    root,
    text="おすすめカラー：ここに表示されます",
    font=("Meiryo", 12)
)
recommend_label.pack(pady=10)

sample_frame = tk.Frame(root)
sample_frame.pack(pady=10)

root.mainloop()
