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

# 8 hours for ours reference
# timeout = 3*60*60
timeout = 10*60*60

name = "slab_ref_sms"
cmd = "mitsuba "
cmd += "slab_sms.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=999999999 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
# run_cmd(cmd, name)
name = "slab_ref_sms_6400spp"
cmd = "mitsuba "
cmd += "slab_sms.xml "
cmd += "-o results/{}.exr ".format(name)
cmd += "-Dspp=6400 "
cmd += "-Dsamples_per_pass=1 "
cmd += "-Dtimeout={} ".format(timeout)
# run_cmd(cmd, name)
