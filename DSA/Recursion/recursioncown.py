def countdown(n):
    if n==0:
        print("end")
        return
    print(n)
    countdown(n-1)
countdown(3)        