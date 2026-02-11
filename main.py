def get_list_of_log():
    with open("network_traffic.log","r",encoding="utf-8") as p:
        return list(map(lambda x:x.split() ,p.readlines()))