import subprocess
import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox

# 自动处理依赖库
try:
    from PIL import Image, ImageOps
    from svglib.svglib import svg2rlg
    from reportlab.graphics import renderPM
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "Pillow", "svglib", "reportlab"])
    from PIL import Image, ImageOps
    from svglib.svglib import svg2rlg
    from reportlab.graphics import renderPM

def Industrial_Vector_Pro():
    # 自动识别打包后的路径 (兼容 PyInstaller)
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    mkbitmap_path = os.path.normpath(os.path.join(base_path, "mkbitmap.exe"))
    potrace_path = os.path.normpath(os.path.join(base_path, "potrace.exe"))

    root = tk.Tk()
    root.withdraw()

    # --- 界面：Smart Contour 模式选择 ---
    choice_window = tk.Toplevel(root)
    choice_window.title("DXF-Convert-Tool")
    choice_window.geometry("400x280")
    choice_window.attributes("-topmost", True)

    selected_mode = tk.BooleanVar(value=False)
    is_confirmed = [False]

    def select_mode(mode):
        selected_mode.set(mode)
        is_confirmed[0] = True
        choice_window.destroy()

    tk.Label(choice_window, text="VectorDraft", font=("微软雅黑", 12, "bold"), fg="#004A99").pack(pady=10)
    tk.Label(choice_window, text="请根据源图类型选择处理引擎", font=("微软雅黑", 9)).pack()

    btn_line = tk.Button(choice_window, text="线稿模式 (单线提取)\n适合工程图 / 结果为极细单线", 
                         font=("微软雅黑", 10), bg="#E1F5FE", width=35, height=3,
                         command=lambda: select_mode(True))
    btn_line.pack(pady=10)

    btn_solid = tk.Button(choice_window, text="实心模式 (外廓提取)\n适合实心填充 / 杜绝双线重影", 
                          font=("微软雅黑", 10), bg="#FFF9C4", width=35, height=3,
                          command=lambda: select_mode(False))
    btn_solid.pack(pady=10)

    choice_window.grab_set()
    root.wait_window(choice_window)

    if not is_confirmed[0]: return 

    # --- 文件选择 ---
    is_line_art = selected_mode.get()
    input_img_path = filedialog.askopenfilename(
        title="选择源图片", 
        filetypes=[("支持格式", "*.png *.jpg *.jpeg *.bmp *.svg"), ("所有文件", "*.*")]
    )
    if not input_img_path: return

    output_dxf = filedialog.asksaveasfilename(title="保存 DXF 文件", defaultextension=".dxf")
    if not output_dxf: return

    # 临时文件清理列表
    temp_files = []
    
    try:
        # SVG 兼容逻辑
        if input_img_path.lower().endswith('.svg'):
            print("正在渲染矢量 SVG...")
            drawing = svg2rlg(input_img_path)
            temp_svg_png = os.path.join(os.path.dirname(output_dxf), "temp_v_conv.png")
            renderPM.drawToFile(drawing, temp_svg_png, fmt="PNG", config_canvas={'dpi': 300})
            work_path = temp_svg_png
            temp_files.append(temp_svg_png)
        else:
            work_path = input_img_path

        # 核心处理
        temp_bmp = os.path.join(os.path.dirname(output_dxf), "temp_bridge.bmp")
        temp_pbm = os.path.join(os.path.dirname(output_dxf), "temp_bridge.pbm")
        temp_files.extend([temp_bmp, temp_pbm])

        with Image.open(work_path) as img:
            img = img.convert("RGBA")
            bg = Image.new("RGBA", img.size, (255, 255, 255))
            img = Image.alpha_composite(bg, img).convert("L")
            img = ImageOps.autocontrast(img)
            img.save(temp_bmp, "BMP")

        if is_line_art:
            subprocess.run([mkbitmap_path, temp_bmp, "-f", "2", "-s", "2", "-o", temp_pbm], check=True)
        else:
            subprocess.run([mkbitmap_path, temp_bmp, "-n", "-s", "2", "-o", temp_pbm], check=True)

        subprocess.run([potrace_path, temp_pbm, "-b", "dxf", "-o", output_dxf, "-a", "1"], check=True)
        messagebox.showinfo("成功", f"文件已保存至：\n{output_dxf}")

    except Exception as e:
        messagebox.showerror("错误", f"转换失败：\n{str(e)}")
    finally:
        for f in temp_files:
            if os.path.exists(f): os.remove(f)

if __name__ == "__main__":
    Industrial_Vector_Pro()