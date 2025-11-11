import re
import csv
def main():
    print("Enter text block (multi-line OK, end with Ctrl+D/Ctrl+Z):")
    print("Or enter 'file:filename.txt' to read from a file.")
    if 
    
    text=input().strip()
    pattern=r"\w+@\w+\.\w"
    k=re.findall(pattern,text)
    k=list(set(k))
    with open("Store.csv","a") as f:
         for i in k:
             f.write(i)
    print(f"Found {len(k)} emails.Saved to store.csv")
if __name__=="__main__":
    main()

    



