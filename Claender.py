import calendar

# class DB (저장할 데이터별로 각각다른 입력 형식 필요)
# 	일자별 데이터 DB 
# 	(일간 , 주간,월간,년간)
# 	todo 저장DB
# 	메모장 저장DB
# todo 에 관한 완료,미완료영역을 저장할 DB

# class Calender_DB :
# 	def __init__(self,) :
# calendar.prmonth(2026,1)		
# cd2026 = calendar.monthcalendar(2026,1)
# day_num = calendar.weekday(2026,1,2)
# print(day_num)
# calendar.setfirstweekday(calendar.SUNDAY)
# print(list(calendar.month_name))
# first_day, last_day = calendar.monthrange(2026,2)
# print(f"2026년 2월은{last_day}")
my_db = {
    "2026-01-01":{"todo" : "새해 계획 세우기","memo":"떡국 먹음"},
    "2026-01-02":{"todo":"vㅇㄹㅇㄹ","memo":"ddd"}
}

year = 2026
month = 1
month_2026_01 = calendar.monthcalendar(2026,1)

for week in month_2026_01:
    for day in week :
        if day != 0:
            date_key = f"{year}-{month:02d}-{day:02d}"
            if date_key in my_db:
                content = my_db[date_key]
                print(f"[{day}일] 할 일 : {content['todo']}")
                #나중에는 return 올 바꿔야겠다.
            else :
                print(f"[{day}일] 데이터가 없다")
                #이후에 return None GUI연결 부분생각