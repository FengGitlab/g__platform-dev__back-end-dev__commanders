# coding: utf-8

'''
    三期高光谱星指令生成器
'''

import os
import shutil
import old_commander_common as common

# ----------------------------基本设定----------------------------
# LIB路径
OLD_LIB_CATALOG = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_L1PRODUCE = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_MATCH = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_ADJUST = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_REGATHER = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_CLOUD_DETECT = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_RAD_QC = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_GMT_QC = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/OpenRS/Bin:/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/OpenRS/Bin/modules:/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/OpenRS/Bin/plugins:/mnt/03/dpps/iecas/ZH/pushbroom/lib'
OLD_LIB_REMOVE_STRIP = '/mnt/03/dpps/iecas/ZH/pushbroom/lib'

# 插件路径
OLD_PLUGIN_CATALOG = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/Catalog'
OLD_PLUGIN_L1PRODUCE = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/GeometricPorcess'
OLD_PLUGIN_MATCH = '/mnt/03/dpps/iecas/ZH/bin/OHS_SIFT'
OLD_PLUGIN_ADJUST = '/mnt/03/dpps/iecas/ZH/bin/OHS'
OLD_PLUGIN_REGATHER = '/mnt/03/dpps/iecas/ZH/bin/OHS'
OLD_PLUGIN_CLOUD_DETECT = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/CloudDetection'
OLD_PLUGIN_RAD_QC = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/RadiometricAssement'
OLD_PLUGIN_GMT_QC = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/GeometricAccuracyCheck'
OLD_PLUGIN_REMOVE_STRIP = '/mnt/03/dpps/iecas/ZH/pushbroom/BinTT/RemoveStrip'
# ---------------------------------------------------------------

# --------------------------插件调用模板---------------------------
OLD_PLUGIN_TEMPLATE_CATALOG = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_L1PRODUCE = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_MATCH = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath} 9'
OLD_PLUGIN_TEMPLATE_ADJUST = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath} 10'
OLD_PLUGIN_TEMPLATE_REGATHER = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath} 11'
OLD_PLUGIN_TEMPLATE_CLOUD_DETECT = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_RAD_QC = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_GMT_QC = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
OLD_PLUGIN_TEMPLATE_REMOVE_STRIP = 'LD_LIBRARY_PATH={lib} {plugin} {xmlPath}'
# ----------------------------------------------------------------

# ----------------------------XML模版-----------------------------
OLD_TEMPLATE_CATALOG = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_pbm_catalog_mss" id="{taskId}">
    <inputfilelist num="6">
        <MSSCCD1Dat>{inputDir}/{baseName}_101.RAW</MSSCCD1Dat>
        <MSSCCD2Dat>{inputDir}/{baseName}_201.RAW</MSSCCD2Dat>
        <MSSCCD3Dat>{inputDir}/{baseName}_301.RAW</MSSCCD3Dat>
        <MSSCCD4Dat>{inputDir}/{baseName}_401.RAW</MSSCCD4Dat>
        <MSSCCD5Dat>{inputDir}/{baseName}_501.RAW</MSSCCD5Dat>
        <MSSCCD6Dat>{inputDir}/{baseName}_601.RAW</MSSCCD6Dat>
    </inputfilelist>
    <outputfilelist num="13">
        <CCD1LineTimeFile>{inputDir}/{baseName}_101.time</CCD1LineTimeFile>
        <CCD2LineTimeFile>{inputDir}/{baseName}_201.time</CCD2LineTimeFile>
        <CCD3LineTimeFile>{inputDir}/{baseName}_301.time</CCD3LineTimeFile>
        <CCD4LineTimeFile>{inputDir}/{baseName}_401.time</CCD4LineTimeFile>
        <CCD5LineTimeFile>{inputDir}/{baseName}_501.time</CCD5LineTimeFile>
        <CCD6LineTimeFile>{inputDir}/{baseName}_601.time</CCD6LineTimeFile>
        <AttitudeDataFile>{inputDir}/{baseName}_101.att</AttitudeDataFile>
        <OrbitDataFile>{inputDir}/{baseName}_101.orb</OrbitDataFile>
        <SceneMetaDataFile>{inputDir}/</SceneMetaDataFile>
        <BrowseImageDir>{inputDir}/</BrowseImageDir>
        <ThumbImageDir>{inputDir}/</ThumbImageDir>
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
<task name="zh_pbm_l1product_mss" id="{taskId}">
    <inputfilelist num="15">
        <MSSCCD1Dat>{inputDir}/{baseName}_101.RAW</MSSCCD1Dat>
        <MSSCCD2Dat>{inputDir}/{baseName}_201.RAW</MSSCCD2Dat>
        <MSSCCD3Dat>{inputDir}/{baseName}_301.RAW</MSSCCD3Dat>
        <MSSCCD4Dat>{inputDir}/{baseName}_401.RAW</MSSCCD4Dat>
        <MSSCCD5Dat>{inputDir}/{baseName}_501.RAW</MSSCCD5Dat>
        <MSSCCD6Dat>{inputDir}/{baseName}_601.RAW</MSSCCD6Dat>
        <CCD1LineTimeFile>{inputDir}/{baseName}_101.time</CCD1LineTimeFile>
        <CCD2LineTimeFile>{inputDir}/{baseName}_201.time</CCD2LineTimeFile>
        <CCD3LineTimeFile>{inputDir}/{baseName}_301.time</CCD3LineTimeFile>
        <CCD4LineTimeFile>{inputDir}/{baseName}_401.time</CCD4LineTimeFile>
        <CCD5LineTimeFile>{inputDir}/{baseName}_501.time</CCD5LineTimeFile>
        <CCD6LineTimeFile>{inputDir}/{baseName}_601.time</CCD6LineTimeFile>
        <AttitudeDataFile>{inputDir}/{baseName}_101.att</AttitudeDataFile>
        <OrbitDataFile>{inputDir}/{baseName}_101.orb</OrbitDataFile>
        <SceneMetaDataFile>{inputDir}/{baseName}_{metaIndex}_meta.xml</SceneMetaDataFile>
    </inputfilelist>
    <outputfilelist num="5">
        <L1ProductTIF>{outputDir}/{baseName}_L1A/{baseName}_{metaIndex}_L1A/{baseName}_{metaIndex}_L1A.tif</L1ProductTIF>
        <L1ProductJPG>{outputDir}/{baseName}_L1A/{baseName}_{metaIndex}_L1A/{baseName}_{metaIndex}_L1A.jpg</L1ProductJPG>
        <L1ProductRPC>{outputDir}/{baseName}_L1A/{baseName}_{metaIndex}_L1A/{baseName}_{metaIndex}_L1A_rpc.txt</L1ProductRPC>
        <L1ProductXML>{outputDir}/{baseName}_L1A/{baseName}_{metaIndex}_L1A/{baseName}_{metaIndex}_L1A_meta.xml</L1ProductXML>
        <L1FinishInfoDir>{outputDir}/{baseName}_L1A/{baseName}_{metaIndex}_L1A</L1FinishInfoDir>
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

OLD_TEMPLATE_MATCH = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_cms_match"  id="{taskId}">
    <inputfilelist num="2">
        <BaseBand>{outputDir}/{baseName}_L1A/{baseName}_{metaIndex}_L1A/{baseName}_{metaIndex}_L1A_B{prevBandIndex}_CMOS{ccdIndex}</BaseBand>
        <WarpBand>{outputDir}/{baseName}_L1A/{baseName}_{metaIndex}_L1A/{baseName}_{metaIndex}_L1A_B{nextBandIndex}_CMOS{ccdIndex}</WarpBand>
    </inputfilelist>
    <outputfilelist num="0">
    </outputfilelist>
    <params>
    </params>
</task>
'''

OLD_TEMPLATE_ADJUST = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_cms_adjust" id="{taskId}">
    <inputfilelist num="1">
        <FirstBand>{outputDir}/{baseName}_L1A/{baseName}_{metaIndex}_L1A/{baseName}_{metaIndex}_L1A_B01_CMOS{ccdIndex}</FirstBand>
    </inputfilelist>
    <outputfilelist num="0">
    </outputfilelist>
    <params>
    </params>
</task>
'''

OLD_TEMPLATE_REGATHER = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_cms_regather" id="{taskId}">
    <inputfilelist num="2">
        <LastBand>{outputDir}/{baseName}_L1A/{baseName}_{metaIndex}_L1A/{baseName}_{metaIndex}_L1A_B15_CMOS{ccdIndex}</LastBand>
        <CurBand>{outputDir}/{baseName}_L1A/{baseName}_{metaIndex}_L1A/{baseName}_{metaIndex}_L1A_B{bandIndex}_CMOS{ccdIndex}</CurBand>
    </inputfilelist>
    <outputfilelist num="1">
        <L1ProductDir>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}</L1ProductDir>
    </outputfilelist>
    <params>
    </params>
</task>
'''

OLD_TEMPLATE_CLOUD_DETECT = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_pbm_cloud_detection" id="{taskId}">
    <inputfilelist num="2">
        <CatalogJPG>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1B_B15_CMOS{ccdIndex}.jpg</CatalogJPG>
        <SceneMetaDataFile>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}_meta.xml</SceneMetaDataFile>
    </inputfilelist>
    <outputfilelist num="0">
    </outputfilelist>
</task>
'''

OLD_TEMPLATE_RAD_QC = '''<?xml version="1.0" encoding="UTF-8"?>
<task name="zh_pbm_l1rac" id="{taskId}">
    <inputfilelist num="3">
        <L1ProductTIF>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1B_B15_CMOS{ccdIndex}.tif</L1ProductTIF>
        <L1ProductRPC>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1B_B15_CMOS{ccdIndex}_rpc.txt</L1ProductRPC>
        <L1ProductXML>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1B_B15_CMOS{ccdIndex}_meta.xml</L1ProductXML>
    </inputfilelist>
    <outputfilelist num="2">
        <ProductXML>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}_qual.xml</ProductXML>
        <FinishInfoDir>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}</FinishInfoDir>
    </outputfilelist>
    <params>
        <Satellite>{satellite}</Satellite>
        <Sensor>MSS</Sensor>
        <ProductLevel>1</ProductLevel>
    </params>
</task>
'''

OLD_TEMPLATE_GMT_QC = '''<?xml version="1.0" encoding="UTF-8"?>
<task id="{taskId}" name="zh_pbm_l1gac">
    <inputfilelist num="3">
        <L1ProductTIF>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1B_B15_CMOS{ccdIndex}.tif</L1ProductTIF>
        <L1ProductRPC>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1B_B15_CMOS{ccdIndex}_rpc.txt</L1ProductRPC>
        <L1ProductXML>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1B_B15_CMOS{ccdIndex}_meta.xml</L1ProductXML>
    </inputfilelist>
    <outputfilelist num="2">
        <ProductXML>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}_qual.xml</ProductXML>
        <FinishInfoDir>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}</FinishInfoDir>
    </outputfilelist>
    <params>
        <Satellite>{satellite}</Satellite>
        <Sensor>MSS</Sensor>
        <ProductLevel>1</ProductLevel>
    </params>
</task>
'''

OLD_TEMPLATE_REMOVE_STRIP = '''<?xml version="1.0" encoding="UTF-8"?>
<task id="{taskId}" name="zh_cms_remove_strip">
    <inputfilelist num="1">
        <L1BProductDir>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}/{baseName}_{metaIndex}_L1B_{bandIndex}_CMOS{ccdIndex}.tif</L1BProductDir>
    </inputfilelist>
    <outputfilelist num="1">
        <L1BProductDir>{outputDir}/{baseName}_L1B/{baseName}_{metaIndex}_L1B/{baseName}_{metaIndex}_L1B_CMOS{ccdIndex}</L1BProductDir>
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

    xmlContent = OLD_TEMPLATE_CATALOG.format(
        inputDir=inputDirPath,
        outputDir=outputDirPath,
        baseName=baseName,
        taskId=taskId,
        satellite=satellite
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
    if not os.path.exists(outputDirPath + '/xml/'):
        os.makedirs(outputDirPath + '/xml/')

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
                '/xml/l1produce_{}.param.xml'.format(metaIndex)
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
    if not os.path.exists(outputDirPath + '/xml/'):
        os.makedirs(outputDirPath + '/xml/')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)

    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaIndex = f.split('_')[2]
            for bandIndex in range(1, 32):
                for ccdIndex in range(1, 4):
                    prevBandIndex = bandIndex
                    nextBandIndex = bandIndex + 1
                    taskId = '{}_match_{}_{}_{}_{}'.format(
                        baseName, metaIndex, str(prevBandIndex).zfill(
                            2), str(nextBandIndex).zfill(2), ccdIndex
                    )
                    xmlContent = OLD_TEMPLATE_MATCH.format(
                        inputDir=inputDirPath,
                        outputDir=outputDirPath,
                        baseName=baseName,
                        taskId=taskId,
                        metaIndex=metaIndex,
                        prevBandIndex=str(prevBandIndex).zfill(2),
                        nextBandIndex=str(nextBandIndex).zfill(2),
                        ccdIndex=ccdIndex,
                        satellite=satellite
                    )
                    xmlPath = outputDirPath + '/xml/match_{}_B{}{}_CCD{}.param.xml'.format(
                        metaIndex,
                        str(prevBandIndex).zfill(2),
                        str(nextBandIndex).zfill(2),
                        ccdIndex
                    )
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
    if not os.path.exists(outputDirPath + '/xml/'):
        os.makedirs(outputDirPath + '/xml/')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)

    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaIndex = f.split('_')[2]
            for ccdIndex in range(1, 4):
                taskId = '{}_adjust_{}'.format(baseName, metaIndex)
                xmlContent = OLD_TEMPLATE_ADJUST.format(
                    inputDir=inputDirPath,
                    outputDir=outputDirPath,
                    baseName=baseName,
                    taskId=taskId,
                    metaIndex=metaIndex,
                    ccdIndex=ccdIndex,
                    satellite=satellite
                )
                xmlPath = outputDirPath + '/xml/adjust_{}_CCD{}.param.xml'.format(
                    metaIndex,
                    ccdIndex
                )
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
    if not os.path.exists(outputDirPath + '/xml/'):
        os.makedirs(outputDirPath + '/xml/')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)

    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaIndex = f.split('_')[2]
            for bandIndex in range(1, 33):
                for ccdIndex in range(1, 4):
                    taskId = '{}_regather_{}_{}_{}'.format(
                        baseName, metaIndex, bandIndex, ccdIndex
                    )
                    xmlContent = OLD_TEMPLATE_REGATHER.format(
                        inputDir=inputDirPath,
                        outputDir=outputDirPath,
                        baseName=baseName,
                        taskId=taskId,
                        metaIndex=metaIndex,
                        bandIndex=str(bandIndex).zfill(2),
                        ccdIndex=ccdIndex,
                        satellite=satellite
                    )
                    xmlPath = outputDirPath + '/xml/regather_{}_B{}_CCD{}.param.xml'.format(
                        metaIndex,
                        str(bandIndex).zfill(2),
                        ccdIndex
                    )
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
    if not os.path.exists(outputDirPath + '/xml/'):
        os.makedirs(outputDirPath + '/xml/')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)

    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaIndex = f.split('_')[2]
            for ccdIndex in range(1, 4):
                taskId = '{}_cloud_detect_{}_{}'.format(
                    baseName, metaIndex, ccdIndex
                )
                xmlContent = OLD_TEMPLATE_CLOUD_DETECT.format(
                    inputDir=inputDirPath,
                    outputDir=outputDirPath,
                    baseName=baseName,
                    taskId=taskId,
                    metaIndex=metaIndex,
                    ccdIndex=ccdIndex,
                    satellite=satellite
                )
                xmlPath = outputDirPath + '/xml/cloud_detect_{}_CCD{}.param.xml'.format(
                    metaIndex,
                    ccdIndex
                )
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


def radQc(inputDirPath, outputDirPath):
    '''
        辐射质检
    '''
    if not os.path.exists(outputDirPath + '/xml/'):
        os.makedirs(outputDirPath + '/xml/')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)

    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaIndex = f.split('_')[2]
            for ccdIndex in range(1, 4):
                taskId = '{}_rad_qc_{}_{}'.format(
                    baseName, metaIndex, ccdIndex
                )
                xmlContent = OLD_TEMPLATE_RAD_QC.format(
                    inputDir=inputDirPath,
                    outputDir=outputDirPath,
                    baseName=baseName,
                    taskId=taskId,
                    metaIndex=metaIndex,
                    ccdIndex=ccdIndex,
                    satellite=satellite
                )
                xmlPath = outputDirPath + '/xml/rad_qc_{}_CCD{}.param.xml'.format(
                    metaIndex,
                    ccdIndex
                )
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
    if not os.path.exists(outputDirPath + '/xml/'):
        os.makedirs(outputDirPath + '/xml/')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)

    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaIndex = f.split('_')[2]
            for ccdIndex in range(1, 4):
                taskId = '{}_gmt_qc_{}_{}'.format(
                    baseName, metaIndex, ccdIndex
                )
                xmlContent = OLD_TEMPLATE_RAD_QC.format(
                    inputDir=inputDirPath,
                    outputDir=outputDirPath,
                    baseName=baseName,
                    taskId=taskId,
                    metaIndex=metaIndex,
                    ccdIndex=ccdIndex,
                    satellite=satellite
                )
                xmlPath = outputDirPath + '/xml/gmt_qc_{}_CCD{}.param.xml'.format(
                    metaIndex,
                    ccdIndex
                )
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


def removeStrip(inputDirPath, outputDirPath):
    '''
        去条纹
    '''
    if not os.path.exists(outputDirPath + '/xml/rm'):
        os.makedirs(outputDirPath + '/xml/rm')

    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    satellite = common.nameToSatellite(baseName)

    for f in os.listdir(inputDirPath):
        if f.endswith('_meta.xml'):
            metaIndex = f.split('_')[2]
            for bandIndex in range(1, 33):
                for ccdIndex in range(1, 4):
                    taskId = '{}_remove_strip_{}_{}_{}'.format(
                        baseName, metaIndex, bandIndex, ccdIndex
                    )
                    xmlContent = OLD_TEMPLATE_REMOVE_STRIP.format(
                        inputDir=inputDirPath,
                        outputDir=outputDirPath,
                        baseName=baseName,
                        taskId=taskId,
                        metaIndex=metaIndex,
                        bandIndex=str(bandIndex).zfill(2),
                        ccdIndex=ccdIndex,
                        satellite=satellite
                    )
                    xmlPath = outputDirPath + '/xml/rm/remove_strip_{}_B{}_CCD{}.param.xml'.format(
                        metaIndex,
                        str(bandIndex).zfill(2),
                        ccdIndex
                    )
                    xml = open(xmlPath, 'w')
                    xml.write(xmlContent)
                    scripts.append(
                        OLD_PLUGIN_TEMPLATE_REMOVE_STRIP.format(
                            lib=OLD_LIB_REMOVE_STRIP,
                            plugin=OLD_PLUGIN_REMOVE_STRIP,
                            xmlPath=xmlPath
                        )
                    )
                    tempFiles.append(xmlPath)

    return common.ExecInfo(scripts, tempFiles, outputDirPath)


def transDir(inputDirPath, outputDirPath):
    '''
        目录转换
    '''
    scripts = []
    tempFiles = []

    baseName = os.path.basename(inputDirPath)
    l1bDir = '{}/{}_L1B'.format(outputDirPath, baseName)

    if not os.path.exists(l1bDir):
        raise OSError('L1B目录不存在')

    for l1bMeta in os.listdir(l1bDir):
        for l1bCmos in os.listdir(l1bDir + '/' + l1bMeta):
            cmosParts = l1bCmos.split('_')

            oldPath = l1bDir + '/' + l1bMeta + '/' + l1bCmos
            newParent = l1bDir + '/' + baseName + '_L1B_' + cmosParts[4]
            newPath = newParent + '/' + baseName + '_' + \
                cmosParts[2] + '_L1B_' + cmosParts[4]
            
            if not os.path.exists(newParent):
                os.makedirs(newParent)
                
            shutil.move(oldPath, newPath)

            if not os.listdir(l1bDir + '/' + l1bMeta):
                shutil.rmtree(l1bDir + '/' + l1bMeta)

    scripts.append('echo "pass"')     

    return common.ExecInfo(scripts, tempFiles, outputDirPath)
