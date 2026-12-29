# coding: utf-8

'''
    三期视频星凝视视频模式指令生成器
'''

import os
import old_commander_common as common

# ----------------------------基本设定----------------------------
# LIB路径
OLD_LIB_CATALOG = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_L1PRODUCE = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_MATCH = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_ADJUST = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_REGATHER = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_CLOUD_DETECT = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_GEN_VIDEO = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_RAD_QC = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_GMT_QC = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/OpenRS/Bin:/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/OpenRS/Bin/modules:/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/OpenRS/Bin/plugins:/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_MOTION = '/mnt/ground_system/environment/genzong/lib'
OLD_LIB_CHAOFEN = '/mnt/03/dpps/iecas/ZH/pushbroom/chaofen_Linux/linux_lib/lib'

# 插件路径
OLD_PLUGIN_CATALOG = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/Catalog20200719'
OLD_PLUGIN_L1PRODUCE = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/GeometricPorcess'
OLD_PLUGIN_MATCH = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/Video'
OLD_PLUGIN_ADJUST = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/Video'
OLD_PLUGIN_REGATHER = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/Video'
OLD_PLUGIN_CLOUD_DETECT = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/CloudDetection'
OLD_PLUGIN_GEN_VIDEO = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/Video'
OLD_PLUGIN_RAD_QC = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/RadiometricAssement'
OLD_PLUGIN_GMT_QC = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/GeometricAccuracyCheck'
OLD_PLUGIN_MOTION = '/mnt/ground_system/environment/genzong/sccc'
OLD_PLUGIN_CHAOFEN = '/mnt/03/dpps/iecas/ZH/pushbroom/chaofen_Linux/SRR'
# ---------------------------------------------------------------

# --------------------------插件调用模板---------------------------
OLD_PLUGIN_TEMPLATE_CATALOG = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_L1PRODUCE = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_MATCH = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath} 9'
OLD_PLUGIN_TEMPLATE_ADJUST = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath} 12'
OLD_PLUGIN_TEMPLATE_REGATHER = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath} 13'
OLD_PLUGIN_TEMPLATE_CLOUD_DETECT = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_GEN_VIDEO = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath} 14'
OLD_PLUGIN_TEMPLATE_RAD_QC = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_GMT_QC = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_MOTION = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_CHAOFEN = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
# ----------------------------------------------------------------

# ----------------------------XML模版-----------------------------
OLD_TEMPLATE_CATALOG = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_vdc_catalog" id="{taskId}">
    <inputfilelist num="10">
        <MSSCCD1Dat>{inputDir}/{baseName}_101.RAW</MSSCCD1Dat>
        <MSSCCD2Dat>{inputDir}/{baseName}_102.RAW</MSSCCD2Dat>
        <MSSCCD3Dat>{inputDir}/{baseName}_103.RAW</MSSCCD3Dat>
        <MSSCCD4Dat>{inputDir}/{baseName}_104.RAW</MSSCCD4Dat>
        <MSSCCD5Dat>{inputDir}/{baseName}_105.RAW</MSSCCD5Dat>
        <MSSCCD6Dat>{inputDir}/{baseName}_106.RAW</MSSCCD6Dat>
        <MSSCCD7Dat>{inputDir}/{baseName}_107.RAW</MSSCCD7Dat>
        <MSSCCD8Dat>{inputDir}/{baseName}_108.RAW</MSSCCD8Dat>
        <MSSCCD9Dat>{inputDir}/{baseName}_109.RAW</MSSCCD9Dat>
        <MSSCCD10Dat>{inputDir}/{baseName}_110.RAW</MSSCCD10Dat>
    </inputfilelist>
    <outputfilelist num="17">
        <CCD1LineTimeFile>{inputDir}/{baseName}_101.time</CCD1LineTimeFile>
        <CCD2LineTimeFile>{inputDir}/{baseName}_102.time</CCD2LineTimeFile>
        <CCD3LineTimeFile>{inputDir}/{baseName}_103.time</CCD3LineTimeFile>
        <CCD4LineTimeFile>{inputDir}/{baseName}_104.time</CCD4LineTimeFile>
        <CCD5LineTimeFile>{inputDir}/{baseName}_105.time</CCD5LineTimeFile>
        <CCD6LineTimeFile>{inputDir}/{baseName}_106.time</CCD6LineTimeFile>
        <CCD7LineTimeFile>{inputDir}/{baseName}_107.time</CCD7LineTimeFile>
        <CCD8LineTimeFile>{inputDir}/{baseName}_108.time</CCD8LineTimeFile>
        <CCD9LineTimeFile>{inputDir}/{baseName}_109.time</CCD9LineTimeFile>
        <CCD10LineTimeFile>{inputDir}/{baseName}_110.time</CCD10LineTimeFile>
        <AttitudeDataFile>{inputDir}/{baseName}_101.att</AttitudeDataFile>
        <OrbitDataFile>{inputDir}/{baseName}_101.orb</OrbitDataFile>
        <SceneMetaDataFile>{inputDir}</SceneMetaDataFile>
        <BrowseImageDir>{inputDir}</BrowseImageDir>
        <ThumbImageDir>{inputDir}</ThumbImageDir>
        <LogFileDir>{inputDir}/</LogFileDir>
        <CatalogFinishInfoDir>{inputDir}/</CatalogFinishInfoDir>
    </outputfilelist>
    <params>
        <Satellite>{satellite}_V</Satellite>
        <Sensor>MSS</Sensor>
        <ReceiveStation>CC</ReceiveStation>
        <TrPlanID></TrPlanID>
        <OrbitNum></OrbitNum>
        <DownlinkChannel>1</DownlinkChannel>
    </params>
</task>
'''

OLD_TEMPLATE_L1PRODUCE = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_vdc_l1product" id="{taskId}">
    <inputfilelist num="23">
        <MSSCCD1Dat>{inputDir}/{baseName}_101.RAW</MSSCCD1Dat>
        <MSSCCD2Dat>{inputDir}/{baseName}_102.RAW</MSSCCD2Dat>
        <MSSCCD3Dat>{inputDir}/{baseName}_103.RAW</MSSCCD3Dat>
        <MSSCCD4Dat>{inputDir}/{baseName}_104.RAW</MSSCCD4Dat>
        <MSSCCD5Dat>{inputDir}/{baseName}_105.RAW</MSSCCD5Dat>
        <MSSCCD6Dat>{inputDir}/{baseName}_106.RAW</MSSCCD6Dat>
        <MSSCCD7Dat>{inputDir}/{baseName}_107.RAW</MSSCCD7Dat>
        <MSSCCD8Dat>{inputDir}/{baseName}_108.RAW</MSSCCD8Dat>
        <MSSCCD9Dat>{inputDir}/{baseName}_109.RAW</MSSCCD9Dat>
        <MSSCCD10Dat>{inputDir}/{baseName}_110.RAW</MSSCCD10Dat>
        <CCD1LineTimeFile>{inputDir}/{baseName}_101.time</CCD1LineTimeFile>
        <CCD2LineTimeFile>{inputDir}/{baseName}_102.time</CCD2LineTimeFile>
        <CCD3LineTimeFile>{inputDir}/{baseName}_103.time</CCD3LineTimeFile>
        <CCD4LineTimeFile>{inputDir}/{baseName}_104.time</CCD4LineTimeFile>
        <CCD5LineTimeFile>{inputDir}/{baseName}_105.time</CCD5LineTimeFile>
        <CCD6LineTimeFile>{inputDir}/{baseName}_106.time</CCD6LineTimeFile>
        <CCD7LineTimeFile>{inputDir}/{baseName}_107.time</CCD7LineTimeFile>
        <CCD8LineTimeFile>{inputDir}/{baseName}_108.time</CCD8LineTimeFile>
        <CCD9LineTimeFile>{inputDir}/{baseName}_109.time</CCD9LineTimeFile>
        <CCD10LineTimeFile>{inputDir}/{baseName}_110.time</CCD10LineTimeFile>
        <AttitudeDataFile>{inputDir}/{baseName}_101.att</AttitudeDataFile>
        <OrbitDataFile>{inputDir}/{baseName}_101.orb</OrbitDataFile>
        <SceneMetaDataFile>{inputDir}/{baseName}_{metaIndex}_meta.xml</SceneMetaDataFile>
    </inputfilelist>
    <outputfilelist num="5">
        <L1ProductTIF>{outputDir}/{baseName}_{metaIndex}_L1A_MSS/{baseName}_{metaIndex}_L1A_MSS.tif</L1ProductTIF>
        <L1ProductJPG>{outputDir}/{baseName}_{metaIndex}_L1A_MSS/{baseName}_{metaIndex}_L1A_MSS.jpg</L1ProductJPG>
        <L1ProductRPC>{outputDir}/{baseName}_{metaIndex}_L1A_MSS/{baseName}_{metaIndex}_L1A_MSS_rpc.txt</L1ProductRPC>
        <L1ProductXML>{outputDir}/{baseName}_{metaIndex}_L1A_MSS/{baseName}_{metaIndex}_L1A_MSS_meta.xml</L1ProductXML>
        <L1FinishInfoDir>{outputDir}/{baseName}_{metaIndex}_L1A_MSS/</L1FinishInfoDir>
    </outputfilelist>
    <params>
        <Satellite>{satellite}_V</Satellite>
        <Sensor>MSS</Sensor>
        <ProductLevel>1</ProductLevel>
        <SceneOffset>0%</SceneOffset> 
        <IsDel>0</IsDel>
    </params>
</task>
'''

OLD_TEMPLATE_MATCH = '''<?xml version="1.0" encoding="UTF-8"?>
<task id="{taskId}" name="zh_vcp_match">
    <inputfilelist num="2">
        <BaseBand>{outputDir}/{baseName}_{metaIndex}_L1A_MSS/{baseName}_{metaIndex}_L1A_MSS_CMOS{ccdIndex}</BaseBand>
        <WarpBand>{outputDir}/{baseName}_{nextMetaIndex}_L1A_MSS/{baseName}_{nextMetaIndex}_L1A_MSS_CMOS{ccdIndex}</WarpBand>
    </inputfilelist>
    <outputfilelist num="0">
    </outputfilelist>
    <params>
    </params>
</task>
'''

OLD_TEMPLATE_ADJUST = '''<?xml version="1.0" encoding="UTF-8"?>
<task id="{taskId}" name="zh_vcp_adjust">
    <inputfilelist num="1">
        <FirstBand>{outputDir}/{baseName}_0001_L1A_MSS/{baseName}_0001_L1A_MSS_CMOS{ccdIndex}</FirstBand>
        <LastBand>{outputDir}/{baseName}_{lastMetaIndex}_L1A_MSS/{baseName}_{lastMetaIndex}_L1A_MSS_CMOS{ccdIndex}</LastBand>
    </inputfilelist>
    <outputfilelist num="0">
    </outputfilelist>
    <params>
    </params>
</task>
'''

OLD_TEMPLATE_REGATHER = '''<?xml version="1.0" encoding="UTF-8"?>
<task id="{taskId}" name="zh_vcp_regather">
    <inputfilelist num="2">
        <LastBand>{outputDir}/{baseName}_{centerMetaIndex}_L1A_MSS/{baseName}_{centerMetaIndex}_L1A_MSS_CMOS{ccdIndex}</LastBand>
        <CurBand>{outputDir}/{baseName}_{metaIndex}_L1A_MSS/{baseName}_{metaIndex}_L1A_MSS_CMOS{ccdIndex}</CurBand>
    </inputfilelist>
    <outputfilelist num="1">
        <L1ProductDir>{outputDir}/{baseName}_L1B_MSS_CMOS{ccdIndex}</L1ProductDir>
    </outputfilelist>
    <params>
    </params>
</task>
'''

OLD_TEMPLATE_CLOUD_DETECT = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_vdc_cloud_detection" id="{taskId}">
    <inputfilelist num="2">
        <CatalogJPG>{outputDir}/{baseName}_L1B_MSS_CMOS{ccdIndex}/{baseName}_{centerMetaIndex}_L1B_MSS_CMOS{ccdIndex}.jpg</CatalogJPG>
        <SceneMetaDataFile>{outputDir}/{baseName}_L1B_MSS_CMOS{ccdIndex}/{baseName}_L1B_MSS_CMOS{ccdIndex}_meta.xml</SceneMetaDataFile>
    </inputfilelist>
    <outputfilelist num="0">
    </outputfilelist>
</task>
'''

OLD_TEMPLATE_GEN_VIDEO = '''<?xml version="1.0" encoding="UTF-8"?>
<task id="{taskId}" name="zh_vcp_gen_video">
    <inputfilelist num="3">
        <CcdPath>{outputDir}/{baseName}_L1B_MSS_CMOS{ccdIndex}</CcdPath>
        <FirstSceneNum>1</FirstSceneNum>
        <LastSceneNum>{lastMetaIndex}</LastSceneNum>
    </inputfilelist>
    <outputfilelist num="0">
    </outputfilelist>
    <params>
    </params>
</task>
'''

OLD_TEMPLATE_RAD_QC = '''<?xml version="1.0" encoding="UTF-8"?>
<task id="{taskId}" name="zh_vcp_rad_qc">
    <inputfilelist num="1">
        <L1ProductTIF>{outputDir}/{baseName}_L1B_MSS_CMOS{ccdIndex}/{baseName}_{centerMetaIndex}_L1B_MSS_CMOS{ccdIndex}.tif</L1ProductTIF>
    </inputfilelist>
    <outputfilelist num="1">
        <ProductXML>{outputDir}/{baseName}_L1B_MSS_CMOS{ccdIndex}/{baseName}_{centerMetaIndex}_L1B_MSS_CMOS{ccdIndex}_qual.xml</ProductXML>
    </outputfilelist>
    <params>
    </params>
</task>
'''

OLD_TEMPLATE_GMT_QC = '''<?xml version="1.0" encoding="UTF-8"?>
<task id="{taskId}" name="zh_vcp_gmt_qc">
    <inputfilelist num="3">
        <L1ProductTIF>{outputDir}/{baseName}_L1B_MSS_CMOS{ccdIndex}/{baseName}_{centerMetaIndex}_L1B_MSS_CMOS{ccdIndex}.tif</L1ProductTIF>
        <L1ProductRPC>{outputDir}/{baseName}_L1B_MSS_CMOS{ccdIndex}/{baseName}_{centerMetaIndex}_L1B_MSS_CMOS{ccdIndex}_rpc.txt</L1ProductRPC>
        <L1ProductXML>{outputDir}/{baseName}_L1B_MSS_CMOS{ccdIndex}/{baseName}_{centerMetaIndex}_L1B_MSS_CMOS{ccdIndex}_meta.xml</L1ProductXML>
    </inputfilelist>
    <outputfilelist num="1">
        <ProductXML>{outputDir}/{baseName}_L1B_MSS_CMOS{ccdIndex}/{baseName}_{centerMetaIndex}_L1B_MSS_CMOS{ccdIndex}_qual.xml</ProductXML>
    </outputfilelist>
    <params>
    </params>
</task>
'''

OLD_TEMPLATE_MOTION = '''<task name="L2A_Motion" id="{taskId}">
    <inputfilelist num="3">
        <L1BVideoProdDir>{outputDir}/{baseName}_L1B_MSS_CMOS{ccdIndex}</L1BVideoProdDir>
        <FirstFrameID>1</FirstFrameID>
        <LastFrameID>100</LastFrameID>
    </inputfilelist>
    <outputfilelist num="1">
        <L2VideoProdDir>{outputDir}/{baseName}_L1B_MSS_CMOS{ccdIndex}_L2A</L2VideoProdDir>
    </outputfilelist>
    <params>
    </params>
</task>
'''

OLD_TEMPLATE_CHAOFEN = '''<?xml version="1.0" encoding="UTF-8"?>
<task id="{taskId}" name="L1C_SRR" desc="" orderid="">
  <inputfilelist num="3">
    <L1BVideoProdDir>{outputDir}/{baseName}_L1B_MSS_CMOS{ccdIndex}</L1BVideoProdDir>
    <FirstFrameID>1</FirstFrameID>
    <LastFrameID>{metaCount}</LastFrameID>
  </inputfilelist>
  <outputfilelist num="1">
    <L2VideoProdDir>{outputDir}/{baseName}_L1C_MSS_CMOS{ccdIndex}</L2VideoProdDir>
  </outputfilelist>
  <params>
    <FrameUsed>8</FrameUsed>
  </params>
</task>
'''
# ---------------------------------------------------------------
def firstDelete(inputDirPath, outputDirPath):
    '''
        ovs3v这个流程调度用插件生产前删掉_101.AUX   _102.AUX    _101.RAW   _102.RAW这几个文件
    '''

    scripts = []
    tempFiles = []

    for f in os.listdir(inputDirPath):
        if f.endswith('_101.AUX') or f.endswith('_102.AUX') or f.endswith('_101.RAW') or f.endswith('_102.RAW'):
            scripts.append(
                'mv {prev} {next}'.format(
                    prev=os.path.join(inputDirPath, f),
                    next=os.path.join(inputDirPath, f + '.DISABLED')
                )
            )
            
    return common.ExecInfo(scripts, tempFiles, outputDirPath)

def catalog(inputDirPath, outputDirPath):
    '''
        编目
    '''
    if not os.path.exists(outputDirPath + '/xml/catalog'):
        os.makedirs(outputDirPath + '/xml/catalog')

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)
    taskId = '{}_catalog'.format(baseName)

    xmlContent = OLD_TEMPLATE_CATALOG.format(
        inputDir=inputDirPath,
        outputDir=outputDirPath,
        baseName=baseName,
        taskId=taskId,
        satellite=satellite
    )
    xmlPath = outputDirPath + '/xml/catalog/catalog.param.xml'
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

    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaIndex = f.split('_')[2]
            taskId = '{}_l1produce_{}'.format(baseName, metaIndex)
            xmlContent = OLD_TEMPLATE_L1PRODUCE.format(
                inputDir=inputDirPath,
                outputDir=outputDirPath,
                baseName=baseName,
                taskId=taskId,
                metaIndex=metaIndex,
                satellite=satellite
            )
            xmlPath = outputDirPath + \
                '/xml/l1produce/l1produce_{}.param.xml'.format(metaIndex)
            xml = open(xmlPath, 'w')
            xml.write(xmlContent)
            scripts.append(
                OLD_PLUGIN_TEMPLATE_L1PRODUCE.format(
                    lib=OLD_LIB_L1PRODUCE,
                    plugin=OLD_PLUGIN_L1PRODUCE,
                    xmlPath=xmlPath
                )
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

    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaIndex = f.split('_')[2]
            nextMetaIndex = str(int(metaIndex) + 1).zfill(4)
            for ccdIndex in range(1, 6):
                taskId = '{}_match_{}_{}_{}'.format(
                    baseName, metaIndex, nextMetaIndex, ccdIndex)
                xmlContent = OLD_TEMPLATE_MATCH.format(
                    inputDir=inputDirPath,
                    outputDir=outputDirPath,
                    baseName=baseName,
                    taskId=taskId,
                    metaIndex=metaIndex,
                    nextMetaIndex=nextMetaIndex,
                    satellite=satellite,
                    ccdIndex=ccdIndex
                )
                xmlPath = outputDirPath + \
                    '/xml/match/match_{}_{}_{}.param.xml'.format(
                        metaIndex, nextMetaIndex, ccdIndex)
                xml = open(xmlPath, 'w')
                xml.write(xmlContent)
                scripts.append(
                    OLD_PLUGIN_TEMPLATE_MATCH.format(
                        lib=OLD_LIB_MATCH,
                        plugin=OLD_PLUGIN_MATCH,
                        xmlPath=xmlPath
                    )
                )
                tempFiles.append(xmlPath)

    return common.ExecInfo(scripts, tempFiles, outputDirPath)


def adjust(inputDirPath, outputDirPath):
    '''
        平差
    '''
    if not os.path.exists(outputDirPath + '/xml/adjust'):
        os.makedirs(outputDirPath + '/xml/adjust')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)

    metaCount = 0
    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaCount += 1

    lastMetaIndex = str(metaCount).zfill(4)
    for ccdIndex in range(1, 6):
        taskId = '{}_adjust_{}'.format(baseName, ccdIndex)
        xmlContent = OLD_TEMPLATE_ADJUST.format(
            inputDir=inputDirPath,
            outputDir=outputDirPath,
            baseName=baseName,
            taskId=taskId,
            lastMetaIndex=lastMetaIndex,
            satellite=satellite,
            ccdIndex=ccdIndex
        )
        xmlPath = outputDirPath + \
            '/xml/adjust/adjust_{}.param.xml'.format(ccdIndex)
        xml = open(xmlPath, 'w')
        xml.write(xmlContent)
        scripts.append(
            OLD_PLUGIN_TEMPLATE_ADJUST.format(
                lib=OLD_LIB_ADJUST,
                plugin=OLD_PLUGIN_ADJUST,
                xmlPath=xmlPath
            )
        )
        tempFiles.append(xmlPath)

    return common.ExecInfo(scripts, tempFiles, outputDirPath)


def regather(inputDirPath, outputDirPath):
    '''
        重采
    '''
    if not os.path.exists(outputDirPath + '/xml/regather'):
        os.makedirs(outputDirPath + '/xml/regather')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)

    metaCount = 0
    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaCount += 1

    centerMetaIndex = str(metaCount / 2).zfill(4)

    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaIndex = f.split('_')[2]
            for ccdIndex in range(1, 6):
                taskId = '{}_regather_{}_{}'.format(
                    baseName, metaIndex, ccdIndex)
                xmlContent = OLD_TEMPLATE_REGATHER.format(
                    inputDir=inputDirPath,
                    outputDir=outputDirPath,
                    baseName=baseName,
                    taskId=taskId,
                    metaIndex=metaIndex,
                    centerMetaIndex=centerMetaIndex,
                    satellite=satellite,
                    ccdIndex=ccdIndex
                )
                xmlPath = outputDirPath + \
                    '/xml/regather/regather_{}_{}.param.xml'.format(
                        metaIndex, ccdIndex)
                xml = open(xmlPath, 'w')
                xml.write(xmlContent)
                scripts.append(
                    OLD_PLUGIN_TEMPLATE_REGATHER.format(
                        lib=OLD_LIB_REGATHER,
                        plugin=OLD_PLUGIN_REGATHER,
                        xmlPath=xmlPath
                    )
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

    metaCount = 0
    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaCount += 1

    centerMetaIndex = str(metaCount / 2).zfill(4)

    for ccdIndex in range(1, 6):
        taskId = '{}_cloud_detect_{}'.format(
            baseName, ccdIndex)
        xmlContent = OLD_TEMPLATE_CLOUD_DETECT.format(
            inputDir=inputDirPath,
            outputDir=outputDirPath,
            baseName=baseName,
            taskId=taskId,
            ccdIndex=ccdIndex,
            centerMetaIndex=centerMetaIndex,
            satellite=satellite
        )
        xmlPath = outputDirPath + \
            '/xml/cloud_detect/cloud_detect_{}_.param.xml'.format(ccdIndex)
        xml = open(xmlPath, 'w')
        xml.write(xmlContent)
        scripts.append(
            OLD_PLUGIN_TEMPLATE_CLOUD_DETECT.format(
                lib=OLD_LIB_CLOUD_DETECT,
                plugin=OLD_PLUGIN_CLOUD_DETECT,
                xmlPath=xmlPath
            )
        )
        tempFiles.append(xmlPath)

    return common.ExecInfo(scripts, tempFiles, outputDirPath)


def genVideo(inputDirPath, outputDirPath):
    '''
        视频生产
    '''
    if not os.path.exists(outputDirPath + '/xml/'):
        os.makedirs(outputDirPath + '/xml/')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)

    metaCount = 0
    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaCount += 1

    lastMetaIndex = str(metaCount).zfill(4)
    for ccdIndex in range(1, 6):
        taskId = '{}_gen_video_{}'.format(baseName, ccdIndex)
        xmlContent = OLD_TEMPLATE_GEN_VIDEO.format(
            inputDir=inputDirPath,
            outputDir=outputDirPath,
            baseName=baseName,
            taskId=taskId,
            lastMetaIndex=lastMetaIndex,
            satellite=satellite,
            ccdIndex=ccdIndex
        )
        xmlPath = outputDirPath + \
            '/xml/gen_video_{}.param.xml'.format(ccdIndex)
        xml = open(xmlPath, 'w')
        xml.write(xmlContent)
        scripts.append(
            OLD_PLUGIN_TEMPLATE_GEN_VIDEO.format(
                lib=OLD_LIB_GEN_VIDEO,
                plugin=OLD_PLUGIN_GEN_VIDEO,
                xmlPath=xmlPath
            )
        )
        tempFiles.append(xmlPath)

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

    metaCount = 0
    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaCount += 1

    centerMetaIndex = str(metaCount / 2).zfill(4)
    for ccdIndex in range(1, 6):
        taskId = '{}_rad_qc_{}'.format(baseName, ccdIndex)
        xmlContent = OLD_TEMPLATE_RAD_QC.format(
            inputDir=inputDirPath,
            outputDir=outputDirPath,
            baseName=baseName,
            taskId=taskId,
            centerMetaIndex=centerMetaIndex,
            satellite=satellite,
            ccdIndex=ccdIndex
        )
        xmlPath = outputDirPath + \
            '/xml/rad_qc/rad_qc_{}.param.xml'.format(ccdIndex)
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

    metaCount = 0
    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaCount += 1

    centerMetaIndex = str(metaCount / 2).zfill(4)
    for ccdIndex in range(1, 6):
        taskId = '{}_gmt_qc_{}'.format(baseName, ccdIndex)
        xmlContent = OLD_TEMPLATE_GMT_QC.format(
            inputDir=inputDirPath,
            outputDir=outputDirPath,
            baseName=baseName,
            taskId=taskId,
            centerMetaIndex=centerMetaIndex,
            satellite=satellite,
            ccdIndex=ccdIndex
        )
        xmlPath = outputDirPath + \
            '/xml/gmt_qc/gmt_qc_{}.param.xml'.format(ccdIndex)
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


def motion(inputDirPath, outputDirPath):
    '''
        跟踪
    '''
    if not os.path.exists(outputDirPath + '/xml/'):
        os.makedirs(outputDirPath + '/xml/')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)

    for ccdIndex in range(1, 6):
        taskId = '{}_motion_{}'.format(baseName, ccdIndex)

        xmlContent = OLD_TEMPLATE_MOTION.format(
            inputDir=inputDirPath,
            outputDir=outputDirPath,
            baseName=baseName,
            taskId=taskId,
            ccdIndex=ccdIndex
        )

        xmlPath = outputDirPath + '/xml/motion_{}.param.xml'.format(ccdIndex)
        xml = open(xmlPath, 'w')
        xml.write(xmlContent)
        scripts.append(
            OLD_PLUGIN_TEMPLATE_MOTION.format(
                lib=OLD_LIB_MOTION,
                plugin=OLD_PLUGIN_MOTION,
                xmlPath=xmlPath
            )
        )
        tempFiles.append(xmlPath)
    return common.ExecInfo(scripts, tempFiles, outputDirPath)


def chaofen(inputDirPath, outputDirPath):
    '''
        超分
    '''
    if not os.path.exists(outputDirPath + '/xml/'):
        os.makedirs(outputDirPath + '/xml/')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)

    metaCount = 0

    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaCount += 1
    
    for ccdIndex in range(1, 6):
        taskId = '{}_chaofen_{}'.format(baseName, ccdIndex)

        xmlContent = OLD_TEMPLATE_CHAOFEN.format(
            inputDir=inputDirPath,
            outputDir=outputDirPath,
            baseName=baseName,
            taskId=taskId,
            metaCount=metaCount,
            ccdIndex=ccdIndex
        )

        xmlPath = outputDirPath + '/xml/chaofen_{}.param.xml'.format(ccdIndex)
        xml = open(xmlPath, 'w')
        xml.write(xmlContent)
        scripts.append(
            OLD_PLUGIN_TEMPLATE_CHAOFEN.format(
                lib=OLD_LIB_CHAOFEN,
                plugin=OLD_PLUGIN_CHAOFEN,
                xmlPath=xmlPath
            )
        )
        tempFiles.append(xmlPath)

    return common.ExecInfo(scripts, tempFiles, outputDirPath)
