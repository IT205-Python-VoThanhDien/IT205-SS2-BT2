print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
    print("Lý do chưa đủ điều kiện:")
    
    if donor_age < 18:
        print("- Bạn chưa đủ độ tuổi quy định (yêu cầu từ 18 tuổi trở lên).")
    if donor_weight < 50:
        print("- Bạn chưa đạt cân nặng tối thiểu (yêu cầu từ 50 kg trở lên).")