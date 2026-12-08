 # Python 3.10 이상 / VS Code에서 실행 / tkinter는 파이썬에 기본 포함 (pip 설치 불필요)  

import tkinter as tk #tinkter를 불러와 프로그램의 화면과 버튼 기능을 만들 수 있게 해줌

from tkinter import messagebox  #경과창과 안래창을 표시하기 위해 messagebox 기능을 불러옴


MAX_TASKS = 10  #한 일 목록에 추가할 수 있는 최대 개수를 10개로 제한함

MAX_LENGTH = 20 #한 가지 할 일의 입력 글자 수를 최대20자로 제안함

tasks = []  #사용자가 입력한 할 일을 저장하기 위해 빈 리스트를 만듦

done = []  #각 할 일의 완료 여부를 저장하기 위해 빈 리스트를 만듦



def clean_text(text):  #clean_text 함수:입력한 문자열의 앞뒤 공백을 정리하는 함수를 정의함

    return text.strip() #clean_text 함수:앞뒤 공백을 제거하고 정리된 문자열을 반환함



def add_task(): #clean_text 함수:새로운 할 일을 목록에 추가하는 기능을 정의함

    text = clean_text(entry.get()) #add_task 함수:새로운 할 일을 목록에 추가하는 기능
    if text == "": ##add_task 함수:입력한 내용이 비어있는지 확인하여 빈 입력 방지

        messagebox.showwarning("경고", "할 일을 입력하세요.") #add_task 함수:입력 내용이 비어있으면 경고함

        return  #add_task 함수:빈 내용을 추가하지 않도록 함수 실행을 종료함

    if len(text) > MAX_LENGTH:  #add_task 함수:입력한 글자 수가 최대 20자를 넘었는지 확인

        messagebox.showinfo("알림", f"할 일은 {MAX_LENGTH}자 이내로 입력하세요.") #add_task 함수:함수 20자를 초과하면 입력 가능한 글자 수를 안내함

        return  #add_task 함수:글자수가 제한을 넘었으므로 추가작업을 중단함

    if len(tasks) >= MAX_TASKS:  #add_task 함수:현재 할 일 개수가 최대 10개 이상인지 확인함

        messagebox.showinfo("알림", f"할 일은 최대 {MAX_TASKS}개까지 가능합니다.") #add_task 할 일이 10개가 도달하묜 추가x 안내창 보여줌

        return  #add_task 함수:최대 개수를 초과하지 않도록 함수 실행을 종료함

    if text in tasks: #add_task 함수:입력한 내용이  기존 목록에 있는지 확인함

        messagebox.showinfo("알림", "이미 같은 할 일이 있습니다.")  #add_task 함수:같은 내용이 있으면 중복 입력 안내창을 보여줌

        return  #add_task 함수:중복된  할 일이 추가되지 않도록 함수를 종료함

    tasks.append(text)  #add_task 함수:새로운 할 일 내용을 tasks리스트에 추가함

    done.append(False) #add_task 함수:새로 추가한 할 일을 미완료 상태인 FALSE로 저장함

    entry.delete(0, tk.END)  #add_task 함수:할 일을 추가한 후 입력창의 내용을 모두 지움

    refresh_list() #add_task 함수:추가된 할 일이 목록에 표시되도록 화면을 갱신함



def toggle_done():  #toggle_done함수:선택한 할 일의 완료 상태를 변경하는 함수를 정의함

    selected = listbox.curselection()  #toggle_done함수:목록에서 선택한 항목의 위치를 가져옴

    if not selected: #toggle_done함수:선택된 항목이 없는지 확인함

        messagebox.showwarning("경고", "완료할 항목을 선택하세요.") #toggle_done함수:완료 할 항목은 선택x 경고창 보여줌

        return #toggle_done함수:선택한 항목이 없으므로 함수 실행을 종료함

    index = selected[0] #toggle_done함수:선택한 항목의 위치번호를 변수에 저장함

    done[index] = not done[index]  #toggle_done함수:선택한 항목의 완료 상태를 반대로 변경함

    refresh_list() #toggle_done함수:변경된 완료 상태를 화면에 반영함



def delete_task():  #선택한 할 일 하나를 삭제하는 함수 정의함

    selected = listbox.curselection()  #목록에서 선택한 항목의 위치를 가져옴

    if not selected: #삭제 할 항목이 선택 되었는지 확인함

        messagebox.showwarning("경고", "삭제할 항목을 선택하세요.") #삭제 할 항목을 선택x면 경고창 보여줌

        return  #선택돤 항목이 없으므로 함수 실행 종료함

    index = selected[0]  #선택한 항목의 위치번호를 저장함

    del tasks[index]  #tasks 리스트에서 선택한 할 일을 삭제함

    del done[index] #odne 라스트에서도 같은 위치의 상태를 삭제함

    refresh_list() #삭제 결과가 화면에 반영되도록 목록을 갱신함



def clear_done():  #완료된 할 일을 모두 삭제하는 함수를 정의함

    i = len(tasks) - 1  #마지막 항목부터 확인하기 위해 인덱스를 설정함

    while i >= 0:  #인덱스가 0이상인 동안 반복하여 항목을 확인함

        if done[i]:  #현재 황목이 완료상태인지 확인함

            del tasks[i]  #완료된 항목을 tasks리스트에서 삭제함

            del done[i]  #done리스트에서도 같은 위치의 상태를 삭제함

        i -= 1  #다음 항목을 확인하기 위해 인덱스 하나를 줄임

    refresh_list() #삭제가 끝난 후 화면 목록을 갱신함



def count_done():#완료된 할 일의 개수를 계산하는 함수를 정의함

    return done.count(True)  #odne리스트에서 TRUE의 개수를 세어 반환함



def count_pending():  #미완료된 할 일의 개수를 계산하는 함수를 정의함

    return len(tasks) - count_done() #전 개수에서 완료된 개수를 뺴서 미완료 개수를 구함



def refresh_list():  #할 일 목록과 상태를 화면에 표시하는 함수를 정의함

    listbox.delete(0, tk.END)  #기존 목록을 모두 지워 중복 표시를 방지함

    done_count = count_done() #완료된 할 일의 개수를 계산하여 변수에 저장함

    for i, task in enumerate(tasks):  #할 일의 위치와 내용을 하나씩 반복함

        mark = "[v]" if done[i] else "[]"  #완료 여부에 따라 V 또는 [] 표시함

        listbox.insert(tk.END, f"{mark} {task}")  #완료 표시와 할 일 내용을 목록에 보여줌

    rate = done_count / len(tasks) * 100 if tasks else 0  #완료율을 계산하고 할 일이 없으면 0을설정함

    status.config(text=f"전체 {len(tasks)}개 / 완료 {done_count}개 / 미완료 {count_pending()}개 / 달성률 {rate:.0f}%") #전체,완료,미완료 개수와 달성율을 화면에 표시함


root = tk.Tk() #프로그램 GUI 화면을 만들기 위해 기본창을 생성함

root.title("할 일 관리 프로그램") #프로그램 창의 제목을 할 일 프로그램으로 설정함

root.geometry("380x440")  #프로그램 창의 가로와 세로의 크기를 380X440으로 설정함



title_label = tk.Label(root, text="할 일 목록", font=("맑은 고딕", 14, "bold")) #할 일 목록 제목을 표시하는 label만들고 굴꼴 크기를 설정함

title_label.pack(pady=8)  #제목을 화면에 배치하고 위아래 여백을 줌



entry = tk.Entry(root, width=30, font=("맑은 고딕", 11))  #할 일을 입력할 entry창을 만들고 너비와 글꼴 설정함

entry.pack(pady=4)  #입력창을 화면에 배치하고 위아래 간격을 설정함

entry.bind("<Return>", lambda event: add_task())  #입력창에서 enter키를 누르면 add_task함수가 실행되도록 연결함



button_frame = tk.Frame(root) #여러 버튼을 모아서 배치하기 위해 frame영역을 생성함

button_frame.pack(pady=4) #버튼을 담을 frame을 화면에 배치하고 여백을 설정함

tk.Button(button_frame, text="추가", width=8, command=add_task).grid(row=0, column=0, padx=3)  #추가버튼 만들고 클릭하면 add_task함수가 실행되도록 연결

tk.Button(button_frame, text="완료 표시", width=8, command=toggle_done).grid(row=0, column=1, padx=3)  #완료표시버튼을 만들고 클릭하면 toggle_done함수가 실행되도록 연결
tk.Button(button_frame, text="삭제", width=8, command=delete_task).grid(row=0, column=2, padx=3)  #삭제버튼을 만들고 클리갛면 delete_task함수가 실행되도록 연결

tk.Button(button_frame, text="완료 항목 지우기", width=18, command=clear_done).grid(row=1, column=0, columnspan=3, pady=4) #완료 항목 지우기 버튼을 만들고 클릭하면 clear_done함수가 실행되도록 연결


listbox = tk.Listbox(root, width=40, height=12, font=("맑은 고딕", 11))  #할 일 목록을 표시학 listboxㄹ 만들고 크기 글꼴 설정

listbox.pack(pady=6)  #listbox를 화면에 비치하고 위아래 여백 줌



status = tk.Label(root, text="", font=("맑은 고딕", 10))  #전체 할 일과 완료개수를 보여줄 상태표시 lable을 생성함

status.pack(pady=4) #상태표시 lable을 화면에 배치하고 여백을 설정함


refresh_list()  #프로그램 시작 시 할 일 목록과 상태를 화면에 표시함

root.mainloop() #프로그램 창을 유지하면서 버튼과 키보드 입력 등이 동작을 처리함