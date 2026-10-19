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
timeout = 50*60
# timeout = 1*60
# timeout = 5
# timeout = 30

block_size = 1024
# block_size = 512

name = "ring_sms_1min_test"
cmd = "mitsuba "
cmd += "sms_visnet_ring.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=999999999 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout=60 "
cmd += "-Dcaustics_biased=false "
cmd += "-Dvisnet_enable=false "
# print(cmd)
# run_cmd(cmd, name)


name = "ring_visnet_1min_sms_test"
cmd = "mitsuba "
cmd += "sms_visnet_ring.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=999999999 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout=60 "
cmd += "-Dcaustics_biased=false "
cmd += "-Dmodel_device=gpu "
cmd += "-Dvisnet_enable=true "
cmd += "-Dvisnet_rr_threshold=0.1 "
cmd += "-Dvisnet_threshold=0.3 "
cmd += "-Dblock_size={} ".format(block_size)
# print(cmd)
# run_cmd(cmd, name)

name = "ring_biassms_1min_test"
cmd = "mitsuba "
cmd += "sms_visnet_ring.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=999999999 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout=60 "
cmd += "-Dcaustics_biased=true "
cmd += "-Dcaustics_max_trials=4 "
cmd += "-Dvisnet_enable=false "
# print(cmd)
# run_cmd(cmd, name)


name = "ring_visnet_1min_biassms_test"
cmd = "mitsuba "
cmd += "sms_visnet_ring.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=999999999 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout=60 "
cmd += "-Dcaustics_biased=true "
cmd += "-Dcaustics_max_trials=4 "
cmd += "-Dmodel_device=gpu "
cmd += "-Dvisnet_enable=true "
cmd += "-Dvisnet_rr_threshold=0.1 "
cmd += "-Dvisnet_threshold=0.3 "
cmd += "-Dblock_size={} ".format(block_size)
# print(cmd)
# run_cmd(cmd, name)


name = "ring_sms_50spp_test"
cmd = "mitsuba "
cmd += "sms_visnet_ring.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=50 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
cmd += "-Dcaustics_biased=false "
cmd += "-Dvisnet_enable=false "
# print(cmd)
# run_cmd(cmd, name)

name = "ring_visnet_50spp_sms_test"
cmd = "mitsuba "
cmd += "sms_visnet_ring.xml "
cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
cmd += "-Dspp=50 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
cmd += "-Dcaustics_biased=false "
cmd += "-Dmodel_device=gpu "
cmd += "-Dvisnet_enable=true "
cmd += "-Dvisnet_rr_threshold=0.1 "
cmd += "-Dvisnet_threshold=0.3 "
cmd += "-Dblock_size={} ".format(block_size)
# print(cmd)
# run_cmd(cmd, name)

name = "ring_flow_50spp_test"
cmd = "mitsuba "
cmd += "ring_flow.xml "
cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
cmd += "-Dspp=50 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
cmd += "-Dcaustics_biased=false "

cmd += "-Dmodel_device=gpu "
cmd += "-Dvisnet_enable=true "
cmd += "-Dvisnet_threshold=0.4 "
cmd += "-Dphoton_mode=true "
cmd += "-Dblock_size={} ".format(256)
# print(cmd)
# run_cmd(cmd, name)

name = "ring_flow_path_50spp_test"
cmd = "mitsuba "
cmd += "ring_flow.xml "
cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
cmd += "-Dspp=50 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
cmd += "-Dcaustics_biased=false "
cmd += "-Dmodel_device=gpu "
cmd += "-Dvisnet_enable=true "
cmd += "-Dvisnet_threshold=0.4 "
cmd += "-Dphoton_mode=false "
cmd += "-Dblock_size={} ".format(256)
# print(cmd)
# run_cmd(cmd, name)

name = "ring_flow_50spp_nonvisnet_test"
cmd = "mitsuba "
cmd += "ring_flow.xml "
cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
cmd += "-Dspp=50 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
cmd += "-Dcaustics_biased=false "

cmd += "-Dmodel_device=gpu "
cmd += "-Dvisnet_enable=false "
cmd += "-Dphoton_mode=true "
cmd += "-Dblock_size={} ".format(256)
# print(cmd)
run_cmd(cmd, name)

name = "ring_flow_path_50spp_nonvisnet_test"
cmd = "mitsuba "
cmd += "ring_flow.xml "
cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
cmd += "-Dspp=50 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
cmd += "-Dcaustics_biased=false "
cmd += "-Dmodel_device=gpu "
cmd += "-Dvisnet_enable=false "
cmd += "-Dphoton_mode=false "
cmd += "-Dblock_size={} ".format(256)
# print(cmd)
run_cmd(cmd, name)


# name = "ring_visnet_eval_test"
# cmd = "mitsuba "
# cmd += "sms_visnet_eval_ring.xml "
# cmd += "-o results/{}.exr ".format(name)
# # cmd += "-Dspp=999999999 "
# cmd += "-Dspp=1 "
# cmd += "-Dsamples_per_pass=1 "
# cmd += "-Dtimeout={} ".format(timeout)
# cmd += "-Dcaustics_biased=true "
# cmd += "-Dcaustics_max_trials=128 "
# cmd += "-Dmodel_device=gpu "
# cmd += "-Dvisnet_enable=true "
# cmd += "-Dvisnet_threshold={} ".format(0.3)
# cmd += "-Dblock_size={} ".format(block_size)
# run_cmd(cmd, name)

# visnet evaluation, test on different threshold values
thresholds = [0.1, 0.2, 0.3, 0.4, 0.5]
# thresholds = [0.4, 0.5]
# exit()
for threshold in thresholds:
    name = "ring_visnet_eval_test_{}".format(threshold)
    cmd = "mitsuba "
    cmd += "sms_visnet_eval_ring.xml "
    cmd += "-o results/{}.exr ".format(name)
    # cmd += "-Dspp=999999999 "
    cmd += "-Dspp=1 "
    cmd += "-Dsamples_per_pass=1 "
    cmd += "-Dtimeout={} ".format(timeout)
    cmd += "-Dcaustics_biased=true "
    cmd += "-Dcaustics_max_trials=128 "

    cmd += "-Dmodel_device=gpu "
    cmd += "-Dvisnet_enable=true "
    cmd += "-Dvisnet_threshold={} ".format(threshold)

    cmd += "-Dblock_size={} ".format(block_size)
    # print(cmd)
    # run_cmd(cmd, name)
