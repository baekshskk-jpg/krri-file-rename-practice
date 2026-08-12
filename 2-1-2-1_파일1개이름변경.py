import os

# 대상 폴더 경로
folder_path = r"C:\Users\KRRI\Desktop\KRRI_GENAI\내맘대로"

# 변경 전/후 파일명
old_name = "엑셀1.xlsx"
new_name = "엑셀001.xlsx"

# 전체 경로 만들기
old_path = os.path.join(folder_path, old_name)
new_path = os.path.join(folder_path, new_name)

# 파일 이름 변경
os.rename(old_path, new_path)

print(f"'{old_name}' -> '{new_name}' 이름 변경 완료")
