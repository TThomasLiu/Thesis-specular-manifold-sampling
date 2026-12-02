import os
from subprocess import PIPE, run

try:
    os.mkdir('results')
except:
    pass
try:
    os.mkdir('results/animations')
except:
    pass
try:
    os.mkdir('results/animations/5steps')
except:
    pass
try:
    os.mkdir('results/animations/5steps/gt')
except:
    pass
try:
    os.mkdir('results/animations/misc_obj')
except:
    pass
try:
    os.mkdir('results/animations/misc_obj/gt')
except:
    pass

def run_cmd(command, name):
    print("Render {} ..".format(name))
    result = run(command, stdout=PIPE, stderr=PIPE, universal_newlines=True, shell=True)
    log_str = result.stdout
    with open('results/animations/{}_log.txt'.format(name), 'w') as file:
        file.write(log_str)

# 8 hours for ours reference
# timeout = 3*60*60
timeout = 10*60*60



# ==============================================================
# 5 step move light angle gt
angles = [-50, -25, 0, 25, 50]
for angle in angles:
    name = "slab_ref_sms_{}deg_6400spp".format(angle)
    cmd = "mitsuba "
    cmd += "slab_sms.xml "
    cmd += "-o results/animations/5steps/gt/{}.exr ".format(name)
    cmd += "-Dspp=6400 "
    cmd += "-Dlight_angle={} ".format(angle)
    cmd += "-Dsamples_per_pass=1 "
    cmd += "-Dtimeout={} ".format(timeout)
    # run_cmd(cmd, name)


# ===============================================================
# angles = [-50, -25, 0, 25, 50]
xes = [0]
Y = 0.3
# for angle in angles:
for x in xes:
    angle = -45
    name = "slab_ref_sms_miscobj_x{}".format(x)
    cmd = "mitsuba "
    cmd += "slab_objocclude_sms.xml "
    cmd += "-o results/animations/misc_obj/gt/{}.exr ".format(name)
    cmd += "-Dspp=1 "
    cmd += "-Dmiscobj_angle={} ".format(angle)
    cmd += "-Dmiscobj_x={} ".format(x)
    cmd += "-Dmiscobj_y={} ".format(Y)
    cmd += "-Dsamples_per_pass=1 "
    cmd += "-Dtimeout={} ".format(timeout)
    print(cmd)
    # run_cmd(cmd, name)

# ===============================================================