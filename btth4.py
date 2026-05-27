def main ():
    guess_neeeded_numb = int(79)
    flag = 0
    for i in range (5):
        guess_numb = int (input(f"Lượt đoán {i+1} - Nhập số của bạn: "))
        if (guess_numb > guess_neeeded_numb):
            print ("=> Gợi ý: Số của bạn lớn hơn số may mắn")
        elif (guess_numb < guess_neeeded_numb):
            print ("=> Gợi ý: Số của bạn nhỏ hơn số may mắn")
        elif (guess_numb == guess_neeeded_numb):
            flag = 1
            print ("=> Bạn đoán đúng rồi đó. Bạn tày vậy")
            print ("Trò chơi kết thúc")    
            break
    if flag == 0: 
        print ("Bạn hết lượt đoán rồi")

if __name__ == "__main__":
    main()