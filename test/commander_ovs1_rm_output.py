# coding: utf-8

'''
    OVS1专用删除输出目录
'''

import sys
import os
import json
import core.old_commander_common as commander
import config.config_temp as config_temp

if __name__ == '__main__':
    inputDirPath = sys.argv[1]
    outputDirPath = sys.argv[2]
    if config_temp.loca_dir:
        outputDirPath = config_temp.loca_dir
    
    baseName = os.path.basename(inputDirPath)
    parentName = baseName[0:17]
    date = baseName[5:13]
    execInfo = commander.rmOutput(
        inputDirPath, outputDirPath + '/' + date + '/' + parentName + '/' + baseName
    )
    print json.dumps(execInfo.__dict__, indent=4)
