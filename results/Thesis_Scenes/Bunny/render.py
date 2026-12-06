import os
from subprocess import PIPE, run

try:
    os.mkdir('results')
except:
    pass

def run_cmd(command, name):
    print("Render {} ..".format(name))
    result = run(command, stdout=PIPE, stderr=PIPE, universal_newlines=True, shell=True)
    log_str = result.stdout
    with open('results/{}_log.txt'.format(name), 'w') as file:
        file.write(log_str)

# 5 min for all methods that we want to compare
# timeout = 5*60
timeout = 50*60*60
# timeout = 5
# timeout = 30

block_size = 1024
# block_size = 512

name = "bunny_visnet_sms_300spp"
cmd = "mitsuba "
cmd += "bunny_visnet_sms.xml "
cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
cmd += "-Dspp=300 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
cmd += "-Dcaustics_biased=false "
cmd += "-Dmodel_device=gpu "
cmd += "-Dvisnet_enable=true "
cmd += "-Dvisnet_rr_threshold=0.1 "
cmd += "-Dvisnet_threshold=0.4 "
cmd += "-Dblock_size={} ".format(block_size)
# print(cmd)
# run_cmd(cmd, name)

name = "bunny_sms_300spp"
cmd = "mitsuba "
cmd += "bunny_visnet_sms.xml "
cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
cmd += "-Dspp=300 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
cmd += "-Dcaustics_biased=false "
cmd += "-Dvisnet_enable=false "
cmd += "-Dblock_size={} ".format(block_size)
# print(cmd)
# run_cmd(cmd, name)



# name = "bunny_visnet_sms_10min"
# cmd = "mitsuba "
# cmd += "bunny_visnet_sms.xml "
# cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
# # cmd += "-Dspp=300 "
# cmd += "-Dsamples_per_pass=1 "
# cmd += "-Dtimeout={} ".format(600)
# cmd += "-Dcaustics_biased=false "
# cmd += "-Dmodel_device=gpu "
# cmd += "-Dvisnet_enable=true "
# cmd += "-Dvisnet_rr_threshold=0.1 "
# cmd += "-Dvisnet_threshold=0.4 "
# cmd += "-Dblock_size={} ".format(block_size)
# # print(cmd)
# run_cmd(cmd, name)

# name = "bunny_sms_10min"
# cmd = "mitsuba "
# cmd += "bunny_visnet_sms.xml "
# cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
# # cmd += "-Dspp=300 "
# cmd += "-Dsamples_per_pass=1 "
# cmd += "-Dtimeout={} ".format(600)
# cmd += "-Dcaustics_biased=false "
# cmd += "-Dvisnet_enable=false "
# cmd += "-Dblock_size={} ".format(block_size)
# # print(cmd)
# run_cmd(cmd, name)
name = "bunny_visnet_sms_50min"
cmd = "mitsuba "
cmd += "bunny_visnet_sms.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=999999999 "
# cmd += "-Dspp=300 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(60*50)
cmd += "-Dcaustics_biased=false "
cmd += "-Dmodel_device=gpu "
cmd += "-Dvisnet_enable=true "
cmd += "-Dvisnet_rr_threshold=0.1 "
cmd += "-Dvisnet_threshold=0.4 "
cmd += "-Dblock_size={} ".format(block_size)
# print(cmd)
run_cmd(cmd, name)

name = "bunny_sms_50min"
cmd = "mitsuba "
cmd += "bunny_visnet_sms.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=999999999 "
# cmd += "-Dspp=300 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(60*50)
cmd += "-Dcaustics_biased=false "
cmd += "-Dvisnet_enable=false "
cmd += "-Dblock_size={} ".format(block_size)
# print(cmd)
run_cmd(cmd, name)
print("Done")