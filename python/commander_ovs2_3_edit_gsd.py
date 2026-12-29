# coding: utf-8

'''
    修改ovs2、ovs3的meta.xml文件中的分辨率(0.98->0.9)执行脚本
'''

import sys
import os
import json
import core.old_commander_common as common
import io
from xml.etree import ElementTree 

from os import walk

class CommentedTreeBuilder(ElementTree.TreeBuilder):
    def comment(self, data):
        self.start(ElementTree.Comment, {})
        self.data(data)
        self.end(ElementTree.Comment)

def doEditMetaFile(metaFilePath):
   # 加载XML文件
    parser = ElementTree.XMLParser(target=CommentedTreeBuilder())
    tree = ElementTree.parse(metaFilePath, parser = parser)
    root = tree.getroot()
 
    # 定位到需要替换的元素
    for elem in root.iter('ImageRowGSD'):
    # 读取当前值
        old_value = elem.text
    # 替换值
        new_value = '0.9'
        elem.text = new_value
        
    for elem in root.iter('ImageColumnGSD'):
    # 读取当前值
        old_value = elem.text
    # 替换值
        new_value = '0.9'
        elem.text = new_value
        
    for elem in root.iter('WidthInMeters'):
    # 读取当前值
        old_value = float(elem.text)
    # 替换值
        new_value = (old_value/0.98)*0.9
        elem.text = format(new_value,'.6f')
        
    for elem in root.iter('HeightInMeters'):
    # 读取当前值
        old_value = float(elem.text)
    # 替换值
        new_value = (old_value/0.98)*0.9
        elem.text = format(new_value,'.6f')
    # 保存修改后的XML文件
    tree.write(metaFilePath, 'utf-8', xml_declaration = '1.0')



def editMetaFile(dstDir):
    '''
        修改meta文件
    '''
    scripts = []
    tempFiles = []
    if not os.path.exists(dstDir):
        raise OSError('修改输出的资源目录不存在')
    
    w = walk(dstDir)
    for (dirpath, dirnames, filenames) in w:
        for filename in filenames:
            # 遍历查询meta.xml文件
            if(filename.endswith("meta.xml")):
                doEditMetaFile(os.path.join(dirpath, filename))

       
    scripts = ['echo "edit meta file finish"']     

    return common.ExecInfo(
        scripts, tempFiles, dstDir
    )


if __name__ == '__main__':
    reload(sys)  
    sys.setdefaultencoding('utf8')  
    inputDirPath = sys.argv[1]
    outputDirPath = sys.argv[2]
    if not os.path.exists(inputDirPath):
        raise OSError('资源目录不存在')

    baseName = os.path.basename(inputDirPath)
    date = baseName[5:13]
    dstDir = outputDirPath + '/' + date + '/' + baseName
    execInfo = editMetaFile(dstDir)
    print json.dumps(execInfo.__dict__, indent=4)



