#import os
from pypdf import PdfReader
import hashlib

"""
search_dir = "First 30/PDF_compare"
file1 = os.path.join(search_dir, "test1.pdf")
file2 = os.path.join(search_dir, "test22.pdf")

"""

"""
while True:
    print("COMPARE PDF FILES\n" + "Select the mode of PDF files to compare:")
    print("1. Compare the bytes of the PDF files.")
    print("2. Compare the text content of the PDF files.")
    print("3. Compare the hash values of the PDF files.")
    print("4. Exit.")

    user_choice = input("Enter your choice (1, 2, 3 or 4): ")
    while user_choice not in ["1", "2", "3", "4"]:
        print("Invalid choice. Please enter 1, 2, 3 or 4.")
        user_choice = input("Enter your choice (1, 2, 3 or 4): ")
    if user_choice == "1":
"""

def compare_with_bytes(file1, file2):
        with open(file1, "rb") as f1, open(file2, "rb") as f2:
             return f1.read() == f2.read()
        #     content1 = f1.read()
        #     content2 = f2.read()
        # if content1 == content2:
        #     print("The PDF files are identical.")
        # else:   
        #     print("The PDF files are different.")

    #elif user_choice == "2":

def compare_with_text(file1, file2):
        reader1 = PdfReader(file1)
        reader2 = PdfReader(file2) 
        total_pages_1 = len(reader1.pages)
        total_pages_2 = len(reader2.pages)

        if total_pages_1 != total_pages_2:
             return "page_mismatch"
            # print("The PDF files have different number of pages.")
        else:
            for i in range(total_pages_1):
                text1 = reader1.pages[i].extract_text()
                text2 = reader2.pages[i].extract_text()
                if text1 != text2:
                    return f"content_mismatch"
                    #print(f"The PDF files are different on page {i+1}.")
                    #break
            else:
                #print("The PDF files are identical.")
                return "match"

    #elif user_choice == "3":

def compare_with_hash(file1, file2):
        with open(file1,"rb") as f1, open(file2,"rb") as f2:
            hash1 = hashlib.sha256(f1.read()).hexdigest()
            hash2 = hashlib.sha256(f2.read()).hexdigest()
        if hash1 == hash2:
            #print("The PDF files are identical.")
            return "match"
        else:
            #print("The PDF files are different.")
            return "content_mismatch"

"""
    elif user_choice == "4":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please enter 1, 2, 3 or 4.")
"""