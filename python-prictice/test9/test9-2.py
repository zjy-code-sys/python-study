def func(a,b=10,*args,**kwargs):
    print(f"位置参数a={a}，默认参数b={b}")
    print("可变位置参数args：",args)
    print("可变关键字参数kwargs：",kwargs)

func(1)
func(1,20)
func(a=1,b=30)
func(2,5,6,7,name="zhangsan",age=18)
