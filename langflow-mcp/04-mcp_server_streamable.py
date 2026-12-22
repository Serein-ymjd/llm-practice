from mcp.server.fastmcp import FastMCP


mcp=FastMCP("math_mcp",instructions="用于数学方面的加、减、乘和除运算",
            host="0.0.0.0",port=5000)

@mcp.tool(description="当两个数值相加时，非常有用,调用时必须传入a,b,两个参数")
def math_add(a:float,b:float)->float:
    return a+b

@mcp.tool(description="当两个数值相减时，非常有用,调用时必须传入a,b,两个参数")
def math_sub(a:float,b:float)->float:
    return a-b
@mcp.tool(description="当两个数值相乘时，非常有用,调用时必须传入a,b,两个参数")
def math_mul(a:float,b:float)->float:
    return a*b
@mcp.tool(description="当两个数值相除时，非常有用,调用时必须传入a,b,两个参数")
def math_div(a:float,b:float)->float:
    return a/b

if __name__=="__main__":
    print("启动mcp服务器")
    mcp.run(transport="streamable-http")