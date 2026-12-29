# coding: utf-8

'''
    三期视频星指令生成器
'''

import os
import old_commander_common as common

# ----------------------------基本设定----------------------------
# LIB路径
OLD_LIB_CATALOG = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_L1PRODUCE = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_CLOUD_DETECT = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_RAD_QC = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_GMT_QC = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/OpenRS/Bin:/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/OpenRS/Bin/modules:/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/OpenRS/Bin/plugins:/mnt/03/dpps/iecas/ZH/pushbroom/lib'

# 插件路径
OLD_PLUGIN_CATALOG = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/Catalog'
OLD_PLUGIN_L1PRODUCE = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/GeometricPorcess'
OLD_PLUGIN_CLOUD_DETECT = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/CloudDetection'
OLD_PLUGIN_RAD_QC = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/RadiometricAssement'
OLD_PLUGIN_GMT_QC = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/GeometricAccuracyCheck'
# ---------------------------------------------------------------

# --------------------------插件调用模板---------------------------
OLD_PLUGIN_TEMPLATE_CATALOG = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_L1PRODUCE = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_CLOUD_DETECT = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_RAD_QC = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_GMT_QC = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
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
        <Satellite>{satellite}</Satellite>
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
        <L1ProductTIF>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS.tif</L1ProductTIF>
        <L1ProductJPG>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS.jpg</L1ProductJPG>
        <L1ProductRPC>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS_rpc.txt</L1ProductRPC>
        <L1ProductXML>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS_meta.xml</L1ProductXML>
        <L1FinishInfoDir>{outputDir}/{baseName}_{metaIndex}_L1_MSS/</L1FinishInfoDir>
    </outputfilelist>
    <params>
        <Satellite>{satellite}</Satellite>
        <Sensor>MSS</Sensor>
        <ProductLevel>1</ProductLevel>
        <SceneOffset>0%</SceneOffset>
        <IsDel>0</IsDel>
    </params>
</task>
'''

OLD_TEMPLATE_CLOUD_DETECT = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_vdc_cloud_detection" id="{taskId}">
    <inputfilelist num="2">
        <CatalogJPG>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}.jpg</CatalogJPG>        <!-- 编目后的浏览图有多个，放在l0下面，和metaxml一起 -->
        <SceneMetaDataFile>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}_meta.xml</SceneMetaDataFile>
    </inputfilelist>
    <outputfilelist num="0">
    </outputfilelist>
</task>
'''

OLD_TEMPLATE_RAD_QC = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_vdc_l1rac" id="{taskId}">
    <inputfilelist num="3">
        <L1ProductTIF>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}.tif</L1ProductTIF>
        <L1ProductRPC>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}_rpc.txt</L1ProductRPC>
        <L1ProductXML>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}_meta.xml</L1ProductXML>
    </inputfilelist>
    <outputfilelist num="2">
        <ProductXML>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}_qual.xml</ProductXML>
        <FinishInfoDir>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}</FinishInfoDir>
    </outputfilelist>
    <params>
        <Satellite>{satellite}</Satellite>
        <Sensor>MSS</Sensor>
        <ProductLevel>1</ProductLevel>
    </params>
</task>
'''

OLD_TEMPLATE_GMT_QC = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_vdc_l1gac" id="{taskId}">
    <inputfilelist num="3">
        <L1ProductTIF>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}.tif</L1ProductTIF>
        <L1ProductRPC>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}_rpc.txt</L1ProductRPC>
        <L1ProductXML>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}_meta.xml</L1ProductXML>
    </inputfilelist>
    <outputfilelist num="2">
        <ProductXML>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}_qual.xml</ProductXML>
        <FinishInfoDir>{outputDir}/{baseName}_{metaIndex}_L1_MSS/{baseName}_{metaIndex}_L1_MSS_CMOS{ccdIndex}</FinishInfoDir>
    </outputfilelist>
    <params>
        <Satellite>{satellite}</Satellite>
        <Sensor>MSS</Sensor>
        <ProductLevel>1</ProductLevel>
    </params>
</task>
'''
# ---------------------------------------------------------------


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
            xmlPath = outputDirPath + '/xml/l1produce/l1produce_{}.param.xml'.format(
                metaIndex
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

    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaIndex = f.split('_')[2]
            for ccdIndex in range(1, 6):
                taskId = '{}_cloud_detect_{}_{}'.format(
                    baseName, metaIndex, ccdIndex)
                xmlContent = OLD_TEMPLATE_CLOUD_DETECT.format(
                    inputDir=inputDirPath,
                    outputDir=outputDirPath,
                    baseName=baseName,
                    taskId=taskId,
                    metaIndex=metaIndex,
                    ccdIndex=ccdIndex,
                    satellite=satellite,
                )
                xmlPath = outputDirPath + '/xml/cloud_detect/cloud_detect_{}_{}.param.xml'.format(
                    metaIndex,
                    ccdIndex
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

    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaIndex = f.split('_')[2]
            for ccdIndex in range(1, 6):
                taskId = '{}_rad_qc_{}_{}'.format(
                    baseName, metaIndex, ccdIndex)
                xmlContent = OLD_TEMPLATE_RAD_QC.format(
                    inputDir=inputDirPath,
                    outputDir=outputDirPath,
                    baseName=baseName,
                    taskId=taskId,
                    metaIndex=metaIndex,
                    ccdIndex=ccdIndex,
                    satellite=satellite,
                )
                xmlPath = outputDirPath + '/xml/rad_qc/rad_qc_{}_{}.param.xml'.format(
                    metaIndex,
                    ccdIndex
                )
                xml = open(xmlPath, 'w')
                xml.write(xmlContent)
                scripts.append(
                    OLD_PLUGIN_TEMPLATE_RAD_QC.format(
                        lib=OLD_LIB_RAD_QC,
                        plugin=OLD_PLUGIN_RAD_QC,
                        xmlPath=xmlPath)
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

    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaIndex = f.split('_')[2]
            for ccdIndex in range(1, 6):
                taskId = '{}_gmt_qc_{}_{}'.format(
                    baseName, metaIndex, ccdIndex)
                xmlContent = OLD_TEMPLATE_GMT_QC.format(
                    inputDir=inputDirPath,
                    outputDir=outputDirPath,
                    baseName=baseName,
                    taskId=taskId,
                    metaIndex=metaIndex,
                    ccdIndex=ccdIndex,
                    satellite=satellite,
                )
                xmlPath = outputDirPath + '/xml/gmt_qc/gmt_qc_{}_{}.param.xml'.format(
                    metaIndex,
                    ccdIndex
                )
                xml = open(xmlPath, 'w')
                xml.write(xmlContent)
                scripts.append(
                    OLD_PLUGIN_TEMPLATE_GMT_QC.format(
                        lib=OLD_LIB_GMT_QC,
                        plugin=OLD_PLUGIN_GMT_QC,
                        xmlPath=xmlPath)
                )
                tempFiles.append(xmlPath)

    return common.ExecInfo(scripts, tempFiles, outputDirPath)