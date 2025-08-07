import time
import pandas as pd
import requests
from bs4 import BeautifulSoup
from pyzbar.pyzbar import decode
import cv2

def main():
    def detect_and_decode_qr_code(frame):
        decoded_objects = decode(frame)
        global info_url
        for obj in decoded_objects:
            info_url = obj.data.decode()
            return True
        return False


    cap = cv2.VideoCapture(0)
    while True:
        ret, frame = cap.read()
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        if detect_and_decode_qr_code(gray):
            break
        cv2.imshow('Webcam', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()


    def read_qr_code():
        Data_file_path = "Ist_yr_student_list.xlsx"
        print("Extracted URL:", info_url)
        response = requests.get(info_url)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            td_tags = soup.find_all('td')
            stud_name = str(td_tags[2])
            reg_num = str(td_tags[5])
            stud_name = stud_name.replace("<td>", "").replace("</td>", "")
            reg_num = reg_num.replace("<td>", "").replace("</td>", "")

            print("Student Name:", stud_name)
            print("Registration Number:", reg_num)
            output_df = pd.read_excel(Data_file_path)
            reg_numbers = output_df.iloc[:, 1]
            is_present = False
            for reg_number in reg_numbers:
                if int(reg_number) == int(reg_num):
                    is_present = True
            if is_present:
                print(stud_name + " is Present")
            else:
                print("Absent")
        else:
            print("\nFailed to fetch response or Failed to read the Qr code")

    read_qr_code()

if __name__ == "__main__":
    main()