import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import csv

class StudentManager:
    def __init__(self, root):
        self.root = root
        self.root.title("학생 성적 관리 프로그램")
        self.students = []

        self.create_widgets()
        self.update_status()

    def create_widgets(self):
        # 검색창
        search_frame = tk.Frame(self.root)
        search_frame.pack(pady=5)

        tk.Label(search_frame, text="학생 이름 검색: ").pack(side=tk.LEFT)
        self.search_entry = tk.Entry(search_frame)
        self.search_entry.pack(side=tk.LEFT)
        tk.Button(search_frame, text="검색", command=self.search_student).pack(side=tk.LEFT)
        tk.Button(search_frame, text="전체보기", command=self.display_all_students).pack(side=tk.LEFT)

        # 테이블
        columns = ('name', 'korean', 'english', 'math', 'total', 'average')
        self.tree = ttk.Treeview(self.root, columns=columns, show='headings')

        for col in columns:
            self.tree.heading(col, text=col.capitalize(),
                              command=lambda _col=col: self.sort_by_column(_col))
            self.tree.column(col, width=80)

        self.tree.pack(padx=10, pady=10)

        # 입력창
        input_frame = tk.Frame(self.root)
        input_frame.pack()

        tk.Label(input_frame, text="이름").grid(row=0, column=0)
        tk.Label(input_frame, text="국어").grid(row=0, column=1)
        tk.Label(input_frame, text="영어").grid(row=0, column=2)
        tk.Label(input_frame, text="수학").grid(row=0, column=3)

        self.entry_name = tk.Entry(input_frame)
        self.entry_kor = tk.Entry(input_frame)
        self.entry_eng = tk.Entry(input_frame)
        self.entry_math = tk.Entry(input_frame)

        self.entry_name.grid(row=1, column=0)
        self.entry_kor.grid(row=1, column=1)
        self.entry_eng.grid(row=1, column=2)
        self.entry_math.grid(row=1, column=3)

        tk.Button(input_frame, text="추가", command=self.add_student).grid(row=1, column=4)
        tk.Button(input_frame, text="수정", command=self.edit_student).grid(row=1, column=5)
        tk.Button(input_frame, text="삭제", command=self.delete_student).grid(row=1, column=6)

        # 파일 버튼
        file_frame = tk.Frame(self.root)
        file_frame.pack(pady=5)

        tk.Button(file_frame, text="파일 저장", command=self.save_to_file).pack(side=tk.LEFT, padx=5)
        tk.Button(file_frame, text="파일 불러오기", command=self.load_from_file).pack(side=tk.LEFT, padx=5)

        # 상태 표시
        self.status_label = tk.Label(self.root, text="상태: 프로그램 시작됨", anchor="w")
        self.status_label.pack(fill=tk.X, pady=5)

        self.total_label = tk.Label(self.root, text="총 학생 수: 0명 | 전체 평균: 0.00", anchor="e")
        self.total_label.pack(fill=tk.X)

    def add_student(self):
        name = self.entry_name.get().strip()
        if not name:
            messagebox.showerror("입력 오류", "학생 이름을 입력하세요.")
            return

        try:
            kor = int(self.entry_kor.get())
            eng = int(self.entry_eng.get())
            math = int(self.entry_math.get())
        except ValueError:
            messagebox.showerror("입력 오류", "점수는 숫자로 입력하세요.")
            return

        total = kor + eng + math
        avg = round(total / 3, 2)

        self.students.append({
            'name': name,
            'korean': kor,
            'english': eng,
            'math': math,
            'total': total,
            'average': avg
        })

        self.display_all_students()
        self.clear_entries()
        self.update_status(f"{name} 학생이 추가되었습니다.")

    def edit_student(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("선택 오류", "수정할 학생을 선택하세요.")
            return

        index = self.tree.index(selected[0])
        name = self.entry_name.get().strip()
        if not name:
            messagebox.showerror("입력 오류", "학생 이름을 입력하세요.")
            return

        try:
            kor = int(self.entry_kor.get())
            eng = int(self.entry_eng.get())
            math = int(self.entry_math.get())
        except ValueError:
            messagebox.showerror("입력 오류", "점수는 숫자로 입력하세요.")
            return

        total = kor + eng + math
        avg = round(total / 3, 2)

        self.students[index] = {
            'name': name,
            'korean': kor,
            'english': eng,
            'math': math,
            'total': total,
            'average': avg
        }

        self.display_all_students()
        self.update_status(f"{name} 학생 정보가 수정되었습니다.")
        self.clear_entries()

    def delete_student(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("선택 오류", "삭제할 학생을 선택하세요.")
            return

        index = self.tree.index(selected[0])
        name = self.students[index]['name']
        del self.students[index]
        self.display_all_students()
        self.update_status(f"{name} 학생 정보가 삭제되었습니다.")

    def clear_entries(self):
        self.entry_name.delete(0, tk.END)
        self.entry_kor.delete(0, tk.END)
        self.entry_eng.delete(0, tk.END)
        self.entry_math.delete(0, tk.END)

    def display_all_students(self):
        self.tree.delete(*self.tree.get_children())
        for student in self.students:
            self.tree.insert('', tk.END, values=(
                student['name'],
                student['korean'],
                student['english'],
                student['math'],
                student['total'],
                student['average']
            ))
        self.update_status()
        self.update_summary()

    def search_student(self):
        keyword = self.search_entry.get().strip().lower()
        if not keyword:
            self.display_all_students()
            return

        results = [s for s in self.students if keyword in s['name'].lower()]
        self.tree.delete(*self.tree.get_children())

        for student in results:
            self.tree.insert('', tk.END, values=(
                student['name'],
                student['korean'],
                student['english'],
                student['math'],
                student['total'],
                student['average']
            ))

        self.update_status(f"{len(results)}명의 학생이 검색됨")

    def sort_by_column(self, column):
        reverse = getattr(self, f"{column}_reverse", False)
        self.students.sort(key=lambda x: x[column], reverse=reverse)
        setattr(self, f"{column}_reverse", not reverse)
        self.display_all_students()

    def update_status(self, msg=None):
        if msg:
            self.status_label.config(text=f"상태: {msg}")
        else:
            self.status_label.config(text=f"상태: {len(self.students)}명의 학생 기록됨")

    def update_summary(self):
        total_students = len(self.students)
        if total_students == 0:
            avg_score = 0
        else:
            avg_score = round(sum(s['average'] for s in self.students) / total_students, 2)
        self.total_label.config(text=f"총 학생 수: {total_students}명 | 전체 평균: {avg_score}")

    def save_to_file(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV 파일", "*.csv")]
        )
        if not file_path:
            return
        try:
            with open(file_path, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file, fieldnames=['name', 'korean', 'english', 'math', 'total', 'average'])
                writer.writeheader()
                for student in self.students:
                    writer.writerow(student)
            self.update_status("파일 저장 완료")
        except Exception as e:
            messagebox.showerror("파일 저장 실패", str(e))

    def load_from_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV 파일", "*.csv")])
        if not file_path:
            return
        try:
            with open(file_path, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                self.students = []
                for row in reader:
                    student = {
                        'name': row['name'],
                        'korean': int(row['korean']),
                        'english': int(row['english']),
                        'math': int(row['math']),
                        'total': int(row['total']),
                        'average': float(row['average'])
                    }
                    self.students.append(student)
            self.display_all_students()
            self.update_status("파일 불러오기 완료")
        except Exception as e:
            messagebox.showerror("파일 불러오기 실패", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManager(root)
    root.mainloop()

