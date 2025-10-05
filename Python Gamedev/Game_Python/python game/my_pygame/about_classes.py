
class device:
    def __init__(self, type_device, ergo_device):
        self.type_device = type_device
        self.ergo_device = ergo_device

class pc(device):
    def __init__(self,type_device, ergo_device,name):
        super().__init__(type_device, ergo_device)
        self.name = name
    
""" 
acer = pc("computer","portable","Acer")
acer.name = "Hewlett_Paccard"
print (acer.name)     """
computer = device("computer","portable")
acer = pc(computer.type_device,computer.ergo_device,"Acer")
print(acer.type_device)



