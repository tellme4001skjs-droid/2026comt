import random
base,home=0,0
coin=int(input("시작하려면 500원을 투입하세요 : ")) #코인 입력


if coin==500: #코인이 500이면 게임시작
         for i in range(1,6): #1부터 5까지 반복
                 one=0 #스윙초기화
                 ball=random.choice([1,2,3,4,5,6,7,8,9])  #투구위치 1~9랜덤으로 선택
                 while not 0<one<10: #스윙위치 1~9일때까지 입력받기
                         one=int(input(str(i)+"회 스윙 위치(1~9)를 입력하세요 : "))
                 if one==ball: #투구위치와 스윙위치가 같을때
                         home=home+1 #홈런에 +1
                         print("투구 위치는",ball,"이다. 스윙 위치는",one,"이다.") #투구위치와 스윙위치 출력
                         print("홈런") #결과
                 elif one-ball==1 or one-ball==-1:
                         base=base+1 #안타에 +1
                         print("투구 위치는",ball,"이다. 스윙 위치는",one,"이다.")
                         print("안타")
                 else:
                         print("투구 위치는",ball,"이다. 스윙 위치는",one,"이다.")
                         print("헛스윙")
         print("게임 종료 안타 개수는",base,"개이다. 홈런 개수는", home,"개이다.") #결과 출력
else:
         print("금액이 맞지 않아 종료합니다.") #코인이 맞지 않을 경우 종료
                 
