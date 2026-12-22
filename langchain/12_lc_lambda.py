"""
RunnableLambda 包装外部的函数 加入到 chain中

"""
from langchain_core.runnables import RunnableLambda,chain,RunnableParallel

@chain
def add1(x):
    return x + 1
@chain
def add2(x):
    return x * 2
@chain #装饰器 替代了RunnableLambda
def add3(x):
    return x * 3

# run1 = RunnableLambda(add1)
# run2 = RunnableLambda(add2)
# run3 = RunnableLambda(add3)

#链的执行 有先后顺序
# chain= run1 | run2 | run3
# chain= add1 | add2 | add3

#并行运行, 输出是字典
#在RunnableParallel中指定调用的外部函数可以是普通函数
chain = RunnableParallel(one = add1,two =add2,three=add3)
print(chain.invoke(10))
