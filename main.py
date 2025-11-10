import pymupdf

def main():
  f = pymupdf.open('cv/document_20251107_173610.pdf')
  for page in f:
    print(page.get_text())
  
  print('Done')


if __name__ == "__main__":
    main()
