from mcp.server.fastmcp import FastMCP

mcp = FastMCP("math_mcp",instructions="用于数学方面的加.减,乘,除运算")

@mcp.tool("math_add",description="当两个数值相加时,非常有用.")
def math_add(a, b):
    return a + b

@mcp.tool(description="当两个数值相减时，非常有用。")
def math_sub(a, b):
    return a - b

@mcp.tool(description="当两个数值相乘时，非常有用。")
def math_mul(a, b):
    return a * b

@mcp.tool(description="当两个数值相除时，非常有用。")
def math_div(a, b):
    return a / b

if __name__ == '__main__':
    print('启动mcp服务器')
    mcp.run(transport="stdio")