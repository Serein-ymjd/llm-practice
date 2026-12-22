from langserve import RemoteRunnable
chain = RemoteRunnable("http://localhost:8001/python")
print(chain.invoke({"question":"Python是什么"}))

chain1 = RemoteRunnable("http://localhost:8001/mysql")
print(chain.invoke({"question":"mysql是什么"}))

chain2 = RemoteRunnable("http://localhost:8001/shell")
print(chain.invoke({"question":"shell是什么"}))