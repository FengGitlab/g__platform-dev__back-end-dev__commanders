# coding: utf-8

'''
    一期视频星指令生成器
'''

import os
import old_commander_common as common

# ----------------------------基本设定----------------------------
# LIB路径
OLD_LIB_CATALOG = '/mnt/dpps/iecas/ZH/lib'
OLD_LIB_L1PRODUCE = '/mnt/dpps/iecas/ZH/lib'
OLD_LIB_CLOUD_DETECT = '/mnt/dpps/iecas/ZH/lib'
OLD_LIB_MATCH = '/mnt/dpps/iecas/ZH/lib'
OLD_LIB_ADJUST = '/mnt/dpps/iecas/ZH/lib'
OLD_LIB_STRIP_1 = '/mnt/dpps/iecas/ZH/lib'
OLD_LIB_STRIP_2 = '/mnt/dpps/iecas/ZH/lib'
OLD_LIB_STRIP_3 = '/mnt/dpps/iecas/ZH/lib'
OLD_LIB_RAD_QC = '/mnt/dpps/iecas/ZH/lib'
OLD_LIB_GMT_QC = '/mnt/dpps/iecas/ZH/lib:/mnt/dpps/iecas/ZH/bin/OpenRS/Bin'

# 插件路径
OLD_PLUGIN_CATALOG = '/mnt/dpps/iecas/ZH/bin/Catalog'
OLD_PLUGIN_L1PRODUCE = '/mnt/dpps/iecas/ZH/bin/GeometricPorcess'
OLD_PLUGIN_CLOUD_DETECT = '/mnt/dpps/iecas/ZH/bin/CloudDetection'
OLD_PLUGIN_MATCH = '/mnt/dpps/iecas/ZH/bin/Video'
OLD_PLUGIN_ADJUST = '/mnt/dpps/iecas/ZH/bin/Video'
OLD_PLUGIN_STRIP_1 = '/mnt/dpps/iecas/ZH/bin/Video'
OLD_PLUGIN_STRIP_2 = '/mnt/dpps/iecas/ZH/bin/Video'
OLD_PLUGIN_STRIP_3 = '/mnt/dpps/iecas/ZH/bin/Video'
OLD_PLUGIN_RAD_QC = '/mnt/dpps/iecas/ZH/bin/RadiometricAssement'
OLD_PLUGIN_GMT_QC = '/mnt/dpps/iecas/ZH/bin/GeometricAccuracyCheck'
# ---------------------------------------------------------------

# --------------------------插件调用模板---------------------------
OLD_PLUGIN_TEMPLATE_CATALOG = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_L1PRODUCE = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_CLOUD_DETECT = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_MATCH = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath} 2'
OLD_PLUGIN_TEMPLATE_ADJUST = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath} 3'
OLD_PLUGIN_TEMPLATE_STRIP_1 = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath} 7'
OLD_PLUGIN_TEMPLATE_STRIP_2 = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath} 8'
OLD_PLUGIN_TEMPLATE_STRIP_3 = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath} 6'
OLD_PLUGIN_TEMPLATE_RAD_QC = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_GMT_QC = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
# ----------------------------------------------------------------

# ----------------------------XML模版-----------------------------
OLD_TEMPLATE_CATALOG = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_def_catalog_2" id="{taskId}">
    <inputfilelist num="1">
        <VideoDat>{inputDir}/{baseName}_0001.DAT</VideoDat>
    </inputfilelist>
    <outputfilelist num="5">
        <AttitudeDataFile>{inputDir}/{baseName}.att</AttitudeDataFile>
        <OrbitDataFile>{inputDir}/{baseName}.orb</OrbitDataFile>
        <LineTimeFile>{inputDir}/{baseName}.time</LineTimeFile>
        <SceneMetaDataFile>{inputDir}</SceneMetaDataFile>
        <BrowseImageDir>{inputDir}/{baseName}</BrowseImageDir>
    </outputfilelist>
    <params>
        <Satellite>{satellite}</Satellite>
        <Sensor>CMOS</Sensor>
        <SensorMode>HDCX</SensorMode>
        <ReceiveStation></ReceiveStation>
        <TrPlanID></TrPlanID>
        <OrbitNum></OrbitNum>
        <DownlinkChannel></DownlinkChannel>
        <BrowseFrameId>{centerFrame}</BrowseFrameId>
        <FrameNum>{frameNum}</FrameNum>
    </params>
</task>
'''

OLD_TEMPLATE_L1PRODUCE = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_img_L1Aproduct_2" id="{taskId}">
    <inputfilelist num="5">
        <VideoDat>{inputDir}/{baseName}_{frame}.DAT</VideoDat>
        <AttitudeDataFile>{inputDir}/{baseName}.att</AttitudeDataFile>
        <OrbitDataFile>{inputDir}/{baseName}.orb</OrbitDataFile>
        <LineTimeFile>{inputDir}/{baseName}.time</LineTimeFile>
        <SceneMetaDataFile>{inputDir}/{baseName}_{frame}_meta.xml</SceneMetaDataFile>
    </inputfilelist>
    <outputfilelist num="3">
        <L1AProductTIF>{outputDir}/l1produce/{baseName}_{frame}_L1A/{baseName}_{frame}_L1A.tif</L1AProductTIF>
        <L1AProductRPC>{outputDir}/l1produce/{baseName}_{frame}_L1A/{baseName}_{frame}_L1A_rpc.txt</L1AProductRPC>
        <L1AProductXML>{outputDir}/l1produce/{baseName}_{frame}_L1A/{baseName}_{frame}_L1A_meta.xml</L1AProductXML>
    </outputfilelist>
    <params>
        <Satellite>{satellite}</Satellite>
        <Sensor>CMOS</Sensor>
        <SensorMode>HDCX</SensorMode>
        <ProductLevel>L2</ProductLevel>
        <FrameNum>{frameNum}</FrameNum>
        <IsDel>0</IsDel>
    </params>
</task>
'''

OLD_TEMPLATE_CLOUD_DETECT = ''' <?xml version="1.0" encoding="UTF-8"?>
<task name="zh_img_clddist_2" id="{taskId}">
    <inputfilelist num="1">
        <SceneMetaDataFile>{outputDir}/l1produce/{baseName}_{frame}_L1A/{baseName}_{frame}_L1A_meta.xml</SceneMetaDataFile>
    </inputfilelist>
    <outputfilelist num="1">
    </outputfilelist>
    <params>
        <Satellite>{satellite}</Satellite>
        <Sensor>CMOS</Sensor>
    </params>
</task>
'''

OLD_TEMPLATE_MATCH = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_img_L2match_2" id="{taskId}">
    <inputfilelist num="7">
        <L1AVideoProdID>{baseName}_{nextFrame}_L1A</L1AVideoProdID>
        <FirstFrameID>{prevFrameNum}</FirstFrameID>
        <LastFrameID>{nextFrameNum}</LastFrameID>
        <L1AVideoProdDir>{outputDir}/l1produce</L1AVideoProdDir>
        <AttitudeDataFile>{inputDir}/{baseName}.att</AttitudeDataFile>
        <OrbitDataFile>{inputDir}/{baseName}.orb</OrbitDataFile>
        <LineTimeFile>{inputDir}/{baseName}.time</LineTimeFile>
    </inputfilelist>
    <outputfilelist num="2">
        <L1BVideoProdID>{baseName}_{nextFrame}_L1B</L1BVideoProdID>
        <L1BVideoMatchProdDir>{outputDir}/match</L1BVideoMatchProdDir>
    </outputfilelist>
    <params>
        <Satellite>{satellite}</Satellite>
        <Sensor>CMOS</Sensor>
        <ProductLevel>L2</ProductLevel>
        <StartFrameNum>1</StartFrameNum>
        <EndFrameNum>{frameNum}</EndFrameNum>
    </params>
</task>
'''

OLD_TEMPLATE_ADJUST = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_img_L2adjust_2" id="{taskId}">
    <inputfilelist num="8">
        <L1AVideoProdID>{baseName}_0001_L1A</L1AVideoProdID>
        <FirstFrameID>1</FirstFrameID>
        <LastFrameID>{frameNum}</LastFrameID>
        <L1AVideoProdDir>{outputDir}/l1produce/</L1AVideoProdDir>
        <L1BVideoMatchProdDir>{outputDir}/match/</L1BVideoMatchProdDir>
        <AttitudeDataFile>{inputDir}/{baseName}.att</AttitudeDataFile>
        <OrbitDataFile>{inputDir}/{baseName}.orb</OrbitDataFile>
        <LineTimeFile>{inputDir}/{baseName}.time</LineTimeFile>
    </inputfilelist>
    <outputfilelist num="2">
        <L1BVideoProdID>{baseName}_0001_L1B</L1BVideoProdID>
        <L1BVideoMatchProdDir>{outputDir}/match/</L1BVideoMatchProdDir>
    </outputfilelist>
    <params>
        <Satellite>{satellite}</Satellite>
        <Sensor>CMOS</Sensor>
        <ProductLevel>L2</ProductLevel>
        <StartFrameNum>1</StartFrameNum>
        <EndFrameNum>{frameNum}</EndFrameNum>
    </params>
</task>
'''

OLD_TEMPLATE_STRIP_1 = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_img_L2strip1_2" id="{taskId}">
    <inputfilelist num="8">
        <L1AVideoProdID>{baseName}_0001_L1A</L1AVideoProdID>
        <FirstFrameID>1</FirstFrameID>
        <LastFrameID>{frameNum}</LastFrameID>
        <L1AVideoProdDir>{outputDir}/l1produce/</L1AVideoProdDir>
        <L1BVideoMatchProdDir>/{outputDir}/match/</L1BVideoMatchProdDir>
        <AttitudeDataFile>{inputDir}/{baseName}.att</AttitudeDataFile>
        <OrbitDataFile>{inputDir}/{baseName}.orb</OrbitDataFile>
        <LineTimeFile>{inputDir}/{baseName}.time</LineTimeFile>
    </inputfilelist>
    <outputfilelist num="2">
        <L2StripImgProdID>{baseName}</L2StripImgProdID>
        <L2StripImgProdDir>{outputDir}/strip/</L2StripImgProdDir>
    </outputfilelist>
    <params>
        <Satellite>{satellite}</Satellite>
        <Sensor>CMOS</Sensor>
        <ProductLevel>L2</ProductLevel>
        <StartFrameNum>1</StartFrameNum>
        <EndFrameNum>{frameNum}</EndFrameNum>
    </params>
</task>
'''

OLD_TEMPLATE_STRIP_2 = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_img_L2strip2_2" id="{taskId}">
    <inputfilelist num="5">
        <L1AVideoProdID>{baseName}_{frame}_L1A</L1AVideoProdID>
        <ResampleFrameID>{frame}</ResampleFrameID>
        <BaseFrameID>{centerFrame}</BaseFrameID>
        <L1AVideoProdDir>{outputDir}/l1produce/</L1AVideoProdDir>
        <L1BVideoMatchProdDir>{outputDir}/match/</L1BVideoMatchProdDir>
    </inputfilelist>
    <outputfilelist num="3">
        <L2StripImgProdID>{baseName}</L2StripImgProdID>
        <L2StripImgProdDir>{outputDir}/strip/</L2StripImgProdDir>
        <L2StriptempProdDir>{outputDir}/strip_temp/</L2StriptempProdDir>
    </outputfilelist>
    <params>
        <Satellite>{satellite}</Satellite>
        <Sensor>CMOS</Sensor>
        <ProductLevel>L2</ProductLevel>
        <StartFrameNum>1</StartFrameNum>
        <EndFrameNum>{frameNum}</EndFrameNum>
    </params>
</task>
'''

OLD_TEMPLATE_STRIP_3 = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_img_L2strip3_6" id="{taskId}">
    <inputfilelist num="4">
        <FirstFrameID>1</FirstFrameID>
        <LastFrameID>{frameNum}</LastFrameID>
        <L1AVideoProdDir>{outputDir}/l1produce/</L1AVideoProdDir>
        <L2StriptempProdDir>{outputDir}/strip_temp/</L2StriptempProdDir>
    </inputfilelist>
    <outputfilelist num="2">
        <L2StripImgProdID>{baseName}</L2StripImgProdID>
        <L2StripImgProdDir>{outputDir}/strip/</L2StripImgProdDir>
    </outputfilelist>
    <params>
        <Satellite>{satellite}</Satellite>
        <Sensor>CMOS</Sensor>
        <ProductLevel>L2</ProductLevel>
        <StartFrameNum>1</StartFrameNum>
        <EndFrameNum>{frameNum}</EndFrameNum>
    </params>
</task>
'''

OLD_TEMPLATE_RAD_QC = '''<?xml version="1.0" encoding="UTF-8"?>
<task id="{taskId}" name="zh_def_rad_qc_2">
    <inputfilelist num="1">
        <ProductImage>{outputDir}/l1produce/{baseName}_{centerFrame}_L1A/{baseName}_{centerFrame}_L1A.tif</ProductImage>
    </inputfilelist>
    <outputfilelist num="1">
        <QA_Report>{outputDir}/l1produce/{baseName}_{centerFrame}_L1A/{baseName}_{centerFrame}_L1A_qual.xml</QA_Report>
    </outputfilelist>
    <params>
    </params>
</task>
'''

OLD_TEMPLATE_GMT_QC = '''<?xml version="1.0" encoding="UTF-8"?>
<task id="{taskId}" name="zh_def_gmt_qc_2">
    <inputfilelist num="2">
        <ProductImage>{outputDir}/l1produce/{baseName}_{centerFrame}_L1A/{baseName}_{centerFrame}_L1A.tif</ProductImage>
        <ProductMeta>{outputDir}/l1produce/{baseName}_{centerFrame}_L1A/{baseName}_{centerFrame}_L1A_meta.xml</ProductMeta>
    </inputfilelist>
    <outputfilelist num="1">
        <QA_Report>{outputDir}/l1produce/{baseName}_{centerFrame}_L1A/{baseName}_{centerFrame}_L1A_qual.xml</QA_Report>
    </outputfilelist>
    <params>
    </params>
</task>
'''
# ---------------------------------------------------------------


def catalog(inputDirPath, outputDirPath):
    '''
        编目
    '''
    if not os.path.exists(outputDirPath + '/xml/'):
        os.makedirs(outputDirPath + '/xml/')

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)
    taskId = '{}_catalog'.format(baseName)
    frameNum = 0
    for f in os.listdir(inputDirPath):
        if f.endswith(".DAT"):
            frameNum += 1

    centerFrame = frameNum // 2 + 1
    xmlContent = OLD_TEMPLATE_CATALOG.format(
        inputDir=inputDirPath,
        outputDir=outputDirPath,
        baseName=baseName,
        taskId=taskId,
        satellite=satellite,
        centerFrame=centerFrame,
        frameNum=frameNum
    )
    xmlPath = outputDirPath + '/xml/catalog.param.xml'
    xml = open(xmlPath, 'w')
    xml.write(xmlContent)

    scripts = [
        OLD_PLUGIN_TEMPLATE_CATALOG.format(
            lib=OLD_LIB_CATALOG,
            plugin=OLD_PLUGIN_CATALOG,
            xmlPath=xmlPath
        )
    ]
    tempFiles = [xmlPath]
    return common.ExecInfo(scripts, tempFiles, outputDirPath)


def l1produce(inputDirPath, outputDirPath):
    '''
        L1生产
    '''
    if not os.path.exists(outputDirPath + '/xml/l1produce'):
        os.makedirs(outputDirPath + '/xml/l1produce')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)
    frameNum = 0
    for f in os.listdir(inputDirPath):
        if f.endswith(".DAT"):
            frameNum += 1

    for frame in range(1, frameNum + 1):
        taskId = '{}_l1produce_{}'.format(baseName, frame)
        xmlContent = OLD_TEMPLATE_L1PRODUCE.format(
            inputDir=inputDirPath,
            outputDir=outputDirPath,
            baseName=baseName,
            taskId=taskId,
            frame=str(frame).zfill(4),
            satellite=satellite,
            frameNum=frameNum
        )
        xmlPath = outputDirPath + '/xml/l1produce_{}.param.xml'.format(
            str(frame).zfill(4)
        )
        xml = open(xmlPath, 'w')
        xml.write(xmlContent)
        scripts.append(
            OLD_PLUGIN_TEMPLATE_L1PRODUCE.format(
                lib=OLD_LIB_L1PRODUCE,
                plugin=OLD_PLUGIN_L1PRODUCE,
                xmlPath=xmlPath)
        )
        tempFiles.append(xmlPath)

    return common.ExecInfo(scripts, tempFiles, outputDirPath)


def cloudDetect(inputDirPath, outputDirPath):
    '''
        云判
    '''
    if not os.path.exists(outputDirPath + '/xml/cloud_detect'):
        os.makedirs(outputDirPath + '/xml/cloud_detect')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)
    frameNum = 0
    for f in os.listdir(inputDirPath):
        if f.endswith(".DAT"):
            frameNum += 1

    for frame in range(1, frameNum + 1):
        taskId = '{}_cloudDetect_{}'.format(baseName, frame)
        xmlContent = OLD_TEMPLATE_CLOUD_DETECT.format(
            inputDir=inputDirPath,
            outputDir=outputDirPath,
            baseName=baseName,
            taskId=taskId,
            frame=str(frame).zfill(4),
            satellite=satellite
        )
        xmlPath = outputDirPath + '/xml/cloudDetect_{}.param.xml'.format(
            str(frame).zfill(4)
        )
        xml = open(xmlPath, 'w')
        xml.write(xmlContent)
        scripts.append(
            OLD_PLUGIN_TEMPLATE_CLOUD_DETECT.format(
                lib=OLD_LIB_CLOUD_DETECT,
                plugin=OLD_PLUGIN_CLOUD_DETECT,
                xmlPath=xmlPath)
        )
        tempFiles.append(xmlPath)

    return common.ExecInfo(scripts, tempFiles, outputDirPath)


def match(inputDirPath, outputDirPath):
    '''
        匹配
    '''
    if not os.path.exists(outputDirPath + '/xml/match'):
        os.makedirs(outputDirPath + '/xml/match')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)
    frameNum = 0
    for f in os.listdir(inputDirPath):
        if f.endswith(".DAT"):
            frameNum += 1

    for frame in range(1, frameNum):
        taskId = '{}_match_{}'.format(baseName, frame)
        prevFrame = frame
        nextFrame = frame + 1
        xmlContent = OLD_TEMPLATE_MATCH.format(
            inputDir=inputDirPath,
            outputDir=outputDirPath,
            baseName=baseName,
            taskId=taskId,
            frame=str(frame).zfill(4),
            prevFrame=str(prevFrame).zfill(4),
            nextFrame=str(nextFrame).zfill(4),
            prevFrameNum=prevFrame,
            nextFrameNum=nextFrame,
            frameNum=frameNum,
            satellite=satellite
        )
        xmlPath = outputDirPath + '/xml/match/match_{}.param.xml'.format(
            str(frame).zfill(4)
        )
        xml = open(xmlPath, 'w')
        xml.write(xmlContent)
        scripts.append(
            OLD_PLUGIN_TEMPLATE_MATCH.format(
                lib=OLD_LIB_MATCH,
                plugin=OLD_PLUGIN_MATCH,
                xmlPath=xmlPath)
        )
        tempFiles.append(xmlPath)

    return common.ExecInfo(scripts, tempFiles, outputDirPath)


def adjust(inputDirPath, outputDirPath):
    '''
        平差
    '''
    if not os.path.exists(outputDirPath + '/xml/adjust'):
        os.makedirs(outputDirPath + '/xml/adjust')

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)
    taskId = '{}_adjust'.format(baseName)
    frameNum = 0
    for f in os.listdir(inputDirPath):
        if f.endswith(".DAT"):
            frameNum += 1

    xmlContent = OLD_TEMPLATE_ADJUST.format(
        inputDir=inputDirPath,
        outputDir=outputDirPath,
        baseName=baseName,
        taskId=taskId,
        satellite=satellite,
        frameNum=frameNum
    )
    xmlPath = outputDirPath + '/xml/adjust.param.xml'
    xml = open(xmlPath, 'w')
    xml.write(xmlContent)

    scripts = [
        OLD_PLUGIN_TEMPLATE_ADJUST.format(
            lib=OLD_LIB_ADJUST,
            plugin=OLD_PLUGIN_ADJUST,
            xmlPath=xmlPath
        )
    ]
    tempFiles = [xmlPath]
    return common.ExecInfo(scripts, tempFiles, outputDirPath)


def strip1(inputDirPath, outputDirPath):
    '''
        拼接1
    '''
    if not os.path.exists(outputDirPath + '/xml/'):
        os.makedirs(outputDirPath + '/xml/')

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)
    taskId = '{}_strip1'.format(baseName)
    frameNum = 0
    for f in os.listdir(inputDirPath):
        if f.endswith(".DAT"):
            frameNum += 1

    xmlContent = OLD_TEMPLATE_STRIP_1.format(
        inputDir=inputDirPath,
        outputDir=outputDirPath,
        baseName=baseName,
        taskId=taskId,
        satellite=satellite,
        frameNum=frameNum
    )
    xmlPath = outputDirPath + '/xml/strip1.param.xml'
    xml = open(xmlPath, 'w')
    xml.write(xmlContent)

    scripts = [
        OLD_PLUGIN_TEMPLATE_STRIP_1.format(
            lib=OLD_LIB_STRIP_1,
            plugin=OLD_PLUGIN_STRIP_1,
            xmlPath=xmlPath
        )
    ]
    tempFiles = [xmlPath]
    return common.ExecInfo(scripts, tempFiles, outputDirPath)


def strip2(inputDirPath, outputDirPath):
    '''
        拼接2
    '''
    if not os.path.exists(outputDirPath + '/xml/'):
        os.makedirs(outputDirPath + '/xml/')
    if not os.path.exists(outputDirPath + '/strip/'):
        os.makedirs(outputDirPath + '/strip/')
    if not os.path.exists(outputDirPath + '/strip_temp/'):
        os.makedirs(outputDirPath + '/strip_temp/')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)
    frameNum = 0
    for f in os.listdir(inputDirPath):
        if f.endswith(".DAT"):
            frameNum += 1
    centerFrame = frameNum // 2 + 1

    for frame in range(1, frameNum + 1):
        taskId = '{}_strip2_{}'.format(baseName, frame)
        xmlContent = OLD_TEMPLATE_STRIP_2.format(
            inputDir=inputDirPath,
            outputDir=outputDirPath,
            baseName=baseName,
            taskId=taskId,
            frame=str(frame).zfill(4),
            centerFrame=centerFrame,
            frameNum=frameNum,
            satellite=satellite
        )
        xmlPath = outputDirPath + '/xml/strip2_{}.param.xml'.format(
            str(frame).zfill(4)
        )
        xml = open(xmlPath, 'w')
        xml.write(xmlContent)
        scripts.append(
            OLD_PLUGIN_TEMPLATE_STRIP_2.format(
                lib=OLD_LIB_STRIP_2,
                plugin=OLD_PLUGIN_STRIP_2,
                xmlPath=xmlPath)
        )
        tempFiles.append(xmlPath)

    return common.ExecInfo(scripts, tempFiles, outputDirPath)


def strip3(inputDirPath, outputDirPath):
    '''
        拼接3
    '''
    if not os.path.exists(outputDirPath + '/xml/'):
        os.makedirs(outputDirPath + '/xml/')

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)
    taskId = '{}_strip3'.format(baseName)
    frameNum = 0
    for f in os.listdir(inputDirPath):
        if f.endswith(".DAT"):
            frameNum += 1

    xmlContent = OLD_TEMPLATE_STRIP_3.format(
        inputDir=inputDirPath,
        outputDir=outputDirPath,
        baseName=baseName,
        taskId=taskId,
        satellite=satellite,
        frameNum=frameNum
    )
    xmlPath = outputDirPath + '/xml/strip3.param.xml'
    xml = open(xmlPath, 'w')
    xml.write(xmlContent)

    scripts = [
        OLD_PLUGIN_TEMPLATE_STRIP_3.format(
            lib=OLD_LIB_STRIP_3,
            plugin=OLD_PLUGIN_STRIP_3,
            xmlPath=xmlPath
        )
    ]
    tempFiles = [xmlPath]
    return common.ExecInfo(scripts, tempFiles, outputDirPath)


def radQc(inputDirPath, outputDirPath):
    '''
        辐射质检
    '''
    if not os.path.exists(outputDirPath + '/xml/rad_qc'):
        os.makedirs(outputDirPath + '/xml/rad_qc')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)
    taskId = '{}_strip3'.format(baseName)
    frameNum = 0
    for f in os.listdir(inputDirPath):
        if f.endswith(".DAT"):
            frameNum += 1
    centerFrame = frameNum // 2 + 1
    taskId = '{}_rad_qc'.format(baseName)
    xmlContent = OLD_TEMPLATE_RAD_QC.format(
        inputDir=inputDirPath,
        outputDir=outputDirPath,
        baseName=baseName,
        taskId=taskId,
        satellite=satellite,
        centerFrame=str(centerFrame).zfill(4)
    )
    xmlPath = outputDirPath + '/xml/rad_qc.param.xml'
    xml = open(xmlPath, 'w')
    xml.write(xmlContent)
    scripts.append(
        OLD_PLUGIN_TEMPLATE_RAD_QC.format(
            lib=OLD_LIB_RAD_QC,
            plugin=OLD_PLUGIN_RAD_QC,
            xmlPath=xmlPath
        )
    )
    tempFiles.append(xmlPath)

    return common.ExecInfo(scripts, tempFiles, outputDirPath)


def gmtQc(inputDirPath, outputDirPath):
    '''
        几何质检
    '''
    if not os.path.exists(outputDirPath + '/xml/gmt_qc'):
        os.makedirs(outputDirPath + '/xml/gmt_qc')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)
    taskId = '{}_strip3'.format(baseName)
    frameNum = 0
    for f in os.listdir(inputDirPath):
        if f.endswith(".DAT"):
            frameNum += 1
    centerFrame = frameNum // 2 + 1
    taskId = '{}_rad_qc'.format(baseName)
    xmlContent = OLD_TEMPLATE_GMT_QC.format(
        inputDir=inputDirPath,
        outputDir=outputDirPath,
        baseName=baseName,
        taskId=taskId,
        satellite=satellite,
        centerFrame=str(centerFrame).zfill(4)
    )
    xmlPath = outputDirPath + '/xml/gmt_qc.param.xml'
    xml = open(xmlPath, 'w')
    xml.write(xmlContent)
    scripts.append(
        OLD_PLUGIN_TEMPLATE_GMT_QC.format(
            lib=OLD_LIB_GMT_QC,
            plugin=OLD_PLUGIN_GMT_QC,
            xmlPath=xmlPath
        )
    )
    tempFiles.append(xmlPath)

    return common.ExecInfo(scripts, tempFiles, outputDirPath)
