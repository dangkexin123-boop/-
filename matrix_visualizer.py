import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import numpy as np

class MatrixVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("矩阵运算")
        self.root.geometry("1000x700")

        # 两个矩阵数据
        self.matrix_a = np.eye(2)
        self.matrix_b = np.eye(2)

        self._create_ui()

    def _create_ui(self):
        # 左侧：矩阵A输入
        left_frame = ttk.LabelFrame(self.root, text="矩阵 A", padding=10)
        left_frame.grid(row=0, column=0, rowspan=2, padx=10, pady=10, sticky="nsew")

        ttk.Label(left_frame, text="行数:").grid(row=0, column=0, sticky="w")
        self.a_rows = ttk.Spinbox(left_frame, from_=1, to=19, width=5)
        self.a_rows.set(2)
        self.a_rows.grid(row=0, column=1, sticky="w")

        ttk.Label(left_frame, text="列数:").grid(row=1, column=0, sticky="w")
        self.a_cols = ttk.Spinbox(left_frame, from_=1, to=19, width=5)
        self.a_cols.set(2)
        self.a_cols.grid(row=1, column=1, sticky="w")

        ttk.Button(left_frame, text="创建矩阵A", command=self._create_matrix_a).grid(row=2, column=0, columnspan=2, pady=10)

        self.text_a = scrolledtext.ScrolledText(left_frame, width=25, height=20, font=("Courier", 10))
        self.text_a.grid(row=3, column=0, columnspan=2, pady=10)
        self.text_a.bind("<KeyRelease>", lambda e: self._update_matrix_a())

        # 右侧：矩阵B输入
        right_frame = ttk.LabelFrame(self.root, text="矩阵 B", padding=10)
        right_frame.grid(row=0, column=1, rowspan=2, padx=10, pady=10, sticky="nsew")

        ttk.Label(right_frame, text="行数:").grid(row=0, column=0, sticky="w")
        self.b_rows = ttk.Spinbox(right_frame, from_=1, to=19, width=5)
        self.b_rows.set(2)
        self.b_rows.grid(row=0, column=1, sticky="w")

        ttk.Label(right_frame, text="列数:").grid(row=1, column=0, sticky="w")
        self.b_cols = ttk.Spinbox(right_frame, from_=1, to=19, width=5)
        self.b_cols.set(2)
        self.b_cols.grid(row=1, column=1, sticky="w")

        ttk.Button(right_frame, text="创建矩阵B", command=self._create_matrix_b).grid(row=2, column=0, columnspan=2, pady=10)

        self.text_b = scrolledtext.ScrolledText(right_frame, width=25, height=20, font=("Courier", 10))
        self.text_b.grid(row=3, column=0, columnspan=2, pady=10)
        self.text_b.bind("<KeyRelease>", lambda e: self._update_matrix_b())

        # 下方：操作和结果
        bottom_frame = ttk.LabelFrame(self.root, text="操作和结果", padding=10)
        bottom_frame.grid(row=2, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")

        button_frame = ttk.Frame(bottom_frame)
        button_frame.pack(anchor="w", pady=10)

        ttk.Button(button_frame, text="A + B", width=8, command=lambda: self._compute("add")).pack(side="left", padx=2)
        ttk.Button(button_frame, text="A - B", width=8, command=lambda: self._compute("sub")).pack(side="left", padx=2)
        ttk.Button(button_frame, text="A × B", width=8, command=lambda: self._compute("mul")).pack(side="left", padx=2)
        ttk.Button(button_frame, text="A转置", width=8, command=lambda: self._compute("trans_a")).pack(side="left", padx=2)
        ttk.Button(button_frame, text="B转置", width=8, command=lambda: self._compute("trans_b")).pack(side="left", padx=2)
        ttk.Button(button_frame, text="A逆", width=8, command=lambda: self._compute("inv_a")).pack(side="left", padx=2)
        ttk.Button(button_frame, text="B逆", width=8, command=lambda: self._compute("inv_b")).pack(side="left", padx=2)
        ttk.Button(button_frame, text="det(A)", width=8, command=lambda: self._compute("det_a")).pack(side="left", padx=2)
        ttk.Button(button_frame, text="det(B)", width=8, command=lambda: self._compute("det_b")).pack(side="left", padx=2)

        self.result_text = scrolledtext.ScrolledText(bottom_frame, width=95, height=12, font=("Courier", 10))
        self.result_text.pack(pady=10, fill="both", expand=True)

        self.root.columnconfigure(0, weight=1)
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(2, weight=1)

        self._refresh_display()

    def _create_matrix_a(self):
        rows = int(self.a_rows.get())
        cols = int(self.a_cols.get())
        self.matrix_a = np.eye(rows, cols)
        self.text_a.delete("1.0", "end")
        self.text_a.insert("1.0", "\n".join(["\t".join([str(x) for x in row]) for row in self.matrix_a]))

    def _create_matrix_b(self):
        rows = int(self.b_rows.get())
        cols = int(self.b_cols.get())
        self.matrix_b = np.eye(rows, cols)
        self.text_b.delete("1.0", "end")
        self.text_b.insert("1.0", "\n".join(["\t".join([str(x) for x in row]) for row in self.matrix_b]))

    def _update_matrix_a(self):
        try:
            lines = self.text_a.get("1.0", "end-1c").strip().split("\n")
            self.matrix_a = np.array([[float(x) for x in line.split()] for line in lines if line.strip()])
        except:
            pass

    def _update_matrix_b(self):
        try:
            lines = self.text_b.get("1.0", "end-1c").strip().split("\n")
            self.matrix_b = np.array([[float(x) for x in line.split()] for line in lines if line.strip()])
        except:
            pass

    def _refresh_display(self):
        self.result_text.delete("1.0", "end")
        self.result_text.insert("end", f"矩阵 A ({self.matrix_a.shape[0]}×{self.matrix_a.shape[1]}):\n")
        self.result_text.insert("end", self._format_matrix(self.matrix_a) + "\n\n")
        self.result_text.insert("end", f"矩阵 B ({self.matrix_b.shape[0]}×{self.matrix_b.shape[1]}):\n")
        self.result_text.insert("end", self._format_matrix(self.matrix_b))

    def _format_matrix(self, m):
        return "\n".join(["\t".join([f"{x:10.4g}" for x in row]) for row in m])

    def _compute(self, op):
        self._update_matrix_a()
        self._update_matrix_b()
        self.result_text.delete("1.0", "end")

        try:
            if op == "add":
                result = self.matrix_a + self.matrix_b
                self.result_text.insert("end", "A + B =\n" + self._format_matrix(result))
            elif op == "sub":
                result = self.matrix_a - self.matrix_b
                self.result_text.insert("end", "A - B =\n" + self._format_matrix(result))
            elif op == "mul":
                result = self.matrix_a @ self.matrix_b
                self.result_text.insert("end", "A × B =\n" + self._format_matrix(result))
            elif op == "trans_a":
                result = self.matrix_a.T
                self.result_text.insert("end", "A转置 =\n" + self._format_matrix(result))
            elif op == "trans_b":
                result = self.matrix_b.T
                self.result_text.insert("end", "B转置 =\n" + self._format_matrix(result))
            elif op == "inv_a":
                result = np.linalg.inv(self.matrix_a)
                self.result_text.insert("end", "A逆 =\n" + self._format_matrix(result))
            elif op == "inv_b":
                result = np.linalg.inv(self.matrix_b)
                self.result_text.insert("end", "B逆 =\n" + self._format_matrix(result))
            elif op == "det_a":
                result = np.linalg.det(self.matrix_a)
                self.result_text.insert("end", f"det(A) = {result:.6f}")
            elif op == "det_b":
                result = np.linalg.det(self.matrix_b)
                self.result_text.insert("end", f"det(B) = {result:.6f}")
        except np.linalg.LinAlgError as e:
            self.result_text.insert("end", f"错误：{str(e)}")
        except Exception as e:
            self.result_text.insert("end", f"错误：维度不匹配或计算失败\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = MatrixVisualizer(root)
    root.mainloop()
