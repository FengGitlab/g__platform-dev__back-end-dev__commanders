# coding: utf-8

'''
    通用工具合集
'''
import os

def codeToSatellite(code):
    '''
        把卫星代号转为卫星名称
    '''
    # H[A-D][A-Z][0-9]_[0-9]{14}
    # V[A-B][A-Z][0-9]_[0-9]{14}
    # VC[A-Z][0-9]_[0-9]{14}
    if code == 'VA':
        return 'OVS-1A'
    elif code == 'VB':
        return 'OVS-1B'
    elif code == 'VC':
        return 'ovs2_A'
    elif code == 'HA':
        return 'ohs2_A'
    elif code == 'HB':
        return 'ohs2_B'
    elif code == 'HC':
        return 'ohs2_C'
    elif code == 'HD':
        return 'ohs2_D'
    elif code == 'HE':
        return 'ohs3_A'
    elif code == 'HF':
        return 'ohs3_B'
    elif code == 'HG':
        return 'ohs3_C'
    elif code == 'HH':
        return 'ohs3_D'
    elif code == 'VD':
        return 'ovs3_A'


def nameToSatellite(baseName):
    '''
        把生产目录名转为卫星名称
    '''
    return codeToSatellite(baseName[0:2])


def mv(inputDirPath, outputDirPath):
    scripts = ['mv {} {}'.format(inputDirPath, outputDirPath)]
    tempFiles = []
    outputDir = outputDirPath
    return ExecInfo(scripts, tempFiles, outputDir)


def rmOutput(inputDirPath, outputDirPath):
    scripts = ['rm -rf {}'.format(outputDirPath)]
    tempFiles = []
    outputDir = outputDirPath
    return ExecInfo(scripts, tempFiles, outputDir)


class ExecInfo:
    '''
        执行信息封装
    '''

    def __init__(self, scripts, tempFiles, outputDir):
        scripts.sort()
        tempFiles.sort()

        self.scripts = scripts
        self.tempFiles = tempFiles
        self.outputDir = outputDir


def change_permissions_recursive(sourceDirPath,path, mode):
    '''
        设置文件及其下属的权限
    '''
    os.chmod(path,mode)
    for root, dirs, files in os.walk(path, topdown=False):
        for dir in [os.path.join(root,d) for d in dirs]:
            os.chmod(dir, mode)
        for file in [os.path.join(root, f) for f in files]:
            os.chmod(file, mode)
    scripts = []
    scripts.append('echo "set permission to 777"')
    tempFiles = []
    tempFiles.append(path)    
    return ExecInfo(scripts, tempFiles, sourceDirPath)