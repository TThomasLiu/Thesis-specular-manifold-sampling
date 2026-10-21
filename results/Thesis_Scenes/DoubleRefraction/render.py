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

name = "slab_sms_test"
cmd = "mitsuba "
cmd += "slab_sms.xml "
cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
cmd += "-Dspp=5 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
cmd += "-Dcaustics_biased=false "
# cmd += "-Dcaustics_max_trials={} ".format(8)
# run_cmd(cmd, name)

name = "slab_visnet_sms_vis_test"
cmd = "mitsuba "
cmd += "slab_visnet_sms.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=999999999 "
# cmd += "-Dspp=5 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
cmd += "-Dcaustics_biased=false "

# cmd += "-Dcaustics_biased=true "
# cmd += "-Dcaustics_max_trials=8 "

cmd += "-Dmodel_device=gpu "
cmd += "-Dvisnet_enable=true "
cmd += "-Dvisnet_rr_threshold=0.1 "
cmd += "-Dvisnet_threshold=0.4 "

cmd += "-Dblock_size={} ".format(block_size)
# print(cmd)
# run_cmd(cmd, name)

name = "slab_visnet_sms_test"
cmd = "mitsuba "
cmd += "slab_visnet_sms.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=999999999 "
# cmd += "-Dspp=5 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
cmd += "-Dcaustics_biased=false "

# cmd += "-Dcaustics_biased=true "
# cmd += "-Dcaustics_max_trials=8 "

cmd += "-Dvisnet_enable=false "

cmd += "-Dblock_size={} ".format(block_size)
# print(cmd)
# run_cmd(cmd, name)

name = "slab_flow_100spp_test"
cmd = "mitsuba "
cmd += "slab_flow.xml "
cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
cmd += "-Dspp=100 "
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

name = "slab_flow_path_100spp_test"
cmd = "mitsuba "
cmd += "slab_flow.xml "
cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
cmd += "-Dspp=100 "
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

name = "slab_flow_100spp_nonvisnet_test"
cmd = "mitsuba "
cmd += "slab_flow.xml "
cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
cmd += "-Dspp=100 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
cmd += "-Dcaustics_biased=false "

cmd += "-Dmodel_device=gpu "
cmd += "-Dvisnet_enable=false "
cmd += "-Dphoton_mode=true "

cmd += "-Dblock_size={} ".format(256)
# print(cmd)
run_cmd(cmd, name)

name = "slab_flow_path_100spp_nonvisnet_test"
cmd = "mitsuba "
cmd += "slab_flow.xml "
cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
cmd += "-Dspp=100 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
cmd += "-Dcaustics_biased=false "
cmd += "-Dmodel_device=gpu "
cmd += "-Dvisnet_enable=false "
cmd += "-Dphoton_mode=false "
cmd += "-Dblock_size={} ".format(256)
# print(cmd)
run_cmd(cmd, name)


# name = "slab_visnet_eval_test"
# cmd = "mitsuba "
# cmd += "slab_visnet_eval_sms.xml "
# cmd += "-o results/{}.exr ".format(name)
# # cmd += "-Dspp=999999999 "
# cmd += "-Dspp=1 "
# cmd += "-Dsamples_per_pass=1 "
# cmd += "-Dtimeout={} ".format(timeout)
# cmd += "-Dcaustics_biased=true "
# cmd += "-Dcaustics_max_trials=128 "
# cmd += "-Dmodel_device=gpu "
# cmd += "-Dvisnet_enable=true "
# cmd += "-Dvisnet_threshold={} ".format(0.4)
# cmd += "-Dblock_size={} ".format(block_size)
# # print(cmd)
# run_cmd(cmd, name)

# visnet evaluation, test on different threshold values
thresholds = [0.1, 0.2, 0.3, 0.4, 0.5]
# thresholds = [0.4, 0.5]
for threshold in thresholds:
    name = "slab_visnet_eval_test_{}".format(threshold)
    cmd = "mitsuba "
    cmd += "slab_visnet_eval_sms.xml "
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


name = "slab_sms_5min_test"
cmd = "mitsuba "
cmd += "slab_visnet_sms.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=999999999 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout=300 "
cmd += "-Dcaustics_biased=false "
cmd += "-Dvisnet_enable=false "
# print(cmd)
# run_cmd(cmd, name)



name = "slab_visnet_5min_sms_test"
cmd = "mitsuba "
cmd += "slab_visnet_sms.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=999999999 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout=300 "
cmd += "-Dcaustics_biased=false "
cmd += "-Dmodel_device=gpu "
cmd += "-Dvisnet_enable=true "
cmd += "-Dvisnet_rr_threshold=0.1 "
cmd += "-Dvisnet_threshold=0.4 "
cmd += "-Dblock_size={} ".format(block_size)
# print(cmd)
# run_cmd(cmd, name)

name = "slab_biassms_5min_test"
cmd = "mitsuba "
cmd += "slab_visnet_sms.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=999999999 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout=300 "
cmd += "-Dcaustics_biased=true "
cmd += "-Dcaustics_max_trials=4 "
cmd += "-Dvisnet_enable=false "
# print(cmd)
# run_cmd(cmd, name)


name = "slab_visnet_5min_biassms_test"
cmd = "mitsuba "
cmd += "slab_visnet_sms.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=999999999 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout=300 "
cmd += "-Dcaustics_biased=true "
cmd += "-Dcaustics_max_trials=4 "
cmd += "-Dmodel_device=gpu "
cmd += "-Dvisnet_enable=true "
cmd += "-Dvisnet_rr_threshold=0.1 "
cmd += "-Dvisnet_threshold=0.4 "
cmd += "-Dblock_size={} ".format(block_size)
# print(cmd)
# run_cmd(cmd, name)

name = "slab_100spp_sms_test"
cmd = "mitsuba "
cmd += "slab_visnet_sms.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=100 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
cmd += "-Dcaustics_biased=false "
cmd += "-Dvisnet_enable=false "
# print(cmd)
# run_cmd(cmd, name)

name = "slab_visnet_100spp_sms_test"
cmd = "mitsuba "
cmd += "slab_visnet_sms.xml "
cmd += "-o results/{}.exr ".format(name)
# cmd += "-Dspp=999999999 "
cmd += "-Dspp=100 "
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
print("done.")
