import os,json
print(json.dumps(dict(tool='QEMU_VirtIO_IOPS_Matrix_CSV',load=os.getloadavg())))
