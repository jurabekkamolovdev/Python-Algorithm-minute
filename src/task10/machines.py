import sys

def is_natural_number(s):
    """Berilgan satr (string) tabiiy son haqiqiy tekshiradi."""
    return s.isdigit() and int(s) > 0

def main():
    try:
        
        first_line = sys.stdin.readline().strip().split()  # o‘qib olish
        
        if len(first_line) != 2 or not all(is_natural_number(x) for x in first_line):  # Birinchi qatordagi ma’lumotlarni tekshirish
            print("Error: Invalid input")
            return
        
        N, required_time = map(int, first_line)
        
        if N < 2:  # Ikki mashina tanlanishi kerak
            print("Error: Not enough machines")
            return
        
        machines = {}  # Yil bo‘yicha guruhlangan mashinalar
        
        for _ in range(N):   # Keyingi N qatordagi ma’lumotlarni o‘qish
            line = sys.stdin.readline().strip().split()
            
            if len(line) != 3 or not all(is_natural_number(x) for x in line):  # Har bir qator 3 ta son bo‘lishi va tabiiy son bo‘lishi kerak
                print("Error: Invalid input")
                return
            
            year, cost, run_time = map(int, line)
            
            if year not in machines:   # yil bo‘yicha guruhlash
                machines[year] = []
            machines[year].append((cost, run_time))
        
        min_total_cost = float('inf')
        found = False
        
        
        for year, machine_list in machines.items():  # Eng yaxshi mashinalarni tanlash
            if len(machine_list) < 2:
                continue  # Kamida ikkita mashina bo‘lishi kerak
            
            
            machine_list.sort()   # Mashinalarni narxi bo‘yicha saralash
            
            
            for i in range(len(machine_list)):   # Eng arzon ikkita mashinani tanlab ko‘rish
                for j in range(i + 1, len(machine_list)):
                    cost1, time1 = machine_list[i]
                    cost2, time2 = machine_list[j]
                    
                    if time1 + time2 >= required_time:
                        total_cost = cost1 + cost2
                        min_total_cost = min(min_total_cost, total_cost)
                        found = True
                        break 
        
        if found:
            print(min_total_cost)
        else:
            print("Error: No valid machine pair found")
    
    except Exception:
        print("Error: Invalid input")

if __name__ == "__main__":
    main()
