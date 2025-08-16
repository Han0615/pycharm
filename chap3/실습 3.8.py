testStr = "i love you"
z = "i" in testStr; print(z)
z = "love" in testStr; print(z)
z = "you" in testStr; print(z)

testTuple = (1, 2, (3, 4))
z = 1 in testTuple; print(z)
z = (1, 2) in testTuple; print(z)
z = (3, 4) in testTuple; print(z)

testList = [[1, 2], 3, 4]
z = 1 in testList; print(z)
z = (1, 2) in testList; print(z)
z = (3, 4) in testList; print(z)