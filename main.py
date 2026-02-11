def get_list_of_log():
    with open("network_traffic.log","r",encoding="utf-8") as p:
        return list(map(lambda x: x ,[i.strip().split(",") for i in p]))

def get_list_of_source():
    get_list_of_logi = get_list_of_log()
    for_return = list(filter(lambda list:not list[1].startswith("10.") and not list[1].startswith("192.168"),get_list_of_logi))
    return for_return

def sensitive_port():
    get_list_of_source1 = get_list_of_source()
    list_sensitive_port = list(filter(lambda port:port[3] in ("3389","23","22"),get_list_of_source1))
    return list_sensitive_port

def big_size():
    sensitive_port1 = sensitive_port()
    list_big_size = list(filter(lambda item: int(item[5])>5000 ,sensitive_port1))
    return list_big_size
