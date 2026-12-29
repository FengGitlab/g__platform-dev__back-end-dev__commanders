# coding: utf-8

'''
    meta.xml文件修改命令执行脚本
'''

import sys
import os
import json
import core.old_commander_common as common
import io

from os import walk

def doEditMetaFile(metaFilePath):
    # print(metaFilePath)
    file = io.open(metaFilePath, "r", encoding='utf-8')
    lines = file.readlines()
    newLines = []
    for line in lines:
        if(line.startswith("<ProductID>")):
            newLines.append("<!--文件命名中以接收时间代替成像时间-->\n")
        
        if(line.startswith("<ProductTime>")):
            newLines.append("<!--生产时间的类型为北京时间-->\n")

        newLines.append(line.encode("UTF-8"))
    file.close
    with io.open(metaFilePath,'w+',encoding='utf-8') as f:
        # f.writelines(newLines)
        for line in newLines:
            f.write(line.decode('utf-8'))


def editMetaFile(dstDir):
    '''
        修改meta文件
    '''
    scripts = []
    tempFiles = []

    baseName = os.path.basename(dstDir)
    l1bDir = '{}/{}_L1B'.format(dstDir, baseName)

    if not os.path.exists(l1bDir):
        raise OSError('L1B目录不存在')
    
    flag=True
    w = walk(l1bDir)
    for (dirpath, dirnames, filenames) in w:
        for filename in filenames:
            # 遍历查询meta.xml文件
            if(filename.endswith("meta.xml")):
                print(os.path.join(dirpath, filename))
                doEditMetaFile(os.path.join(dirpath, filename))
        #         flag=False
        #         break
        # if not flag:
        #     break
       

    scripts.append('echo "edit meta file finish "')     

    return common.ExecInfo(scripts, tempFiles, outputDirPath)


if __name__ == '__main__':

    inputDirPath = sys.argv[1]
    outputDirPath = sys.argv[2]
    if not os.path.exists(inputDirPath):
        raise OSError('资源目录不存在')

    baseName = os.path.basename(inputDirPath)
    date = baseName[5:13]
    dstDir = outputDirPath + '/' + date + '/' + baseName
    tempFiles = []
    execInfo = editMetaFile(outputDirPath)
    print json.dumps(execInfo.__dict__, indent=4)



