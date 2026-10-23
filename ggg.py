from ipaddress import*
net = ip_network('231.32.255.131/255.255.240.0',0)
for ip in net:
    print(net[-2])