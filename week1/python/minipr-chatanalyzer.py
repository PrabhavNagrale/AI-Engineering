from pathlib import Path
with open(Path(__file__).parent / "chat.txt", "r") as f:
    chat_data = f.readlines()
    dic = {}
    for line in chat_data:
        firsthalf = line.split(":")[0] if "-" in line else None
        sendername = firsthalf.split("-")[1] if firsthalf else None
        if sendername:
            if sendername in dic:
                dic[sendername] += 1
            else:
                dic[sendername] = 1

    print (f"Total messages sent by each sender: {dic}")
        
# i used ai but it was not able to give me the correct output so i used my own logic to get the correct output