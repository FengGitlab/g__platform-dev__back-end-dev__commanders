'''
Author: Qiang Fu
Date: 2024-08-06 14:39:16
LastEditors: Please set LastEditors
LastEditTime: 2024-08-14 13:19:54
Description: Check the orbital status of Zhuhai-1 satellites
'''
# -*- coding: utf-8 -*-
import os
import sys
import re
import shutil
import argparse
import math
from xml.dom import minidom


def wgs84():
    """
    Set basic parameters of WGS84 ellipsoid model
    """
    meta = {}
    meta["SMAA"] = 6378137
    meta["SMIA"] = 6356752.31424518
    meta["IF"] = 298.257223563
    meta["ET"] = 0.0818191908426215
    return meta


def mean(data_ls):
    """
    Calculate mean value of a list of data
    """
    return sum(data_ls) / len(data_ls)


def median(data_ls):
    """
    Calculate median value of a list of data
    """
    sort_ls = sorted(data_ls)
    if len(sort_ls) % 2:
        v_median = sort_ls[int((len(sort_ls)+1)/2)-1]
    else:
        v_median = (sort_ls[int(len(sort_ls)/2)-1] + sort_ls[int(len(sort_ls)/2)])/2
    return v_median


def quartile(data_ls):
    """
    Get quartile of a list of data
    """
    sort_ls = sorted(data_ls)
    if len(sort_ls) % 2:
        sort_left = sort_ls[:int((len(sort_ls)+1)/2)-1]
        sort_right = sort_ls[int((len(sort_ls)+1)/2):]
    else:
        sort_left = sort_ls[:int(len(sort_ls)/2)]
        sort_right = sort_ls[int(len(sort_ls)/2):]
    return list(map(median, [sort_left, sort_ls, sort_right]))


def get_datafmt():
    """
    Set the regular expression format of Zhuhai-1 L0-level data
    :return: Regular expression format
    """
    meta = {}
    meta["L0"] = r"^[H,V]\D{2}\d{1}_\d{14}$"
    return meta


def get_datalist(d_path, d_fmt):
    """
    Filter the normal Zhuhai-1 L0-level data
    :params d_path: stored path
    :params d_fmt: regular expression format
    :return: list of requiring data in absolute path
    """
    d_list = []
    files = os.listdir(d_path)
    for file in files:
        if re.match(d_fmt, file, 0):
            d_list.append(os.path.join(d_path, file))
    return d_list


def dist_ecef(data, elli_meta, flg_bkp=0, **kwargs):
    """
    Calculate satellite height referring to WGS84 ellipsoid
    :params data: the path of L0-level data
    :params elli_meta: dictionary of ellipsoid model
    :params flg_bkp: whether backup of orbit file is required. 0 is No (default) and 1 is Yes
    :params kwargs:
        path_bkp: the path of backup of orbit file if required
    :return: 
        [True, list of satellite height] if error points exist,
        or [False, None] if error points don't exist
    """
    d_name = os.path.basename(data)
    orb_file = os.path.join(data, d_name + '_101.orb')
    try:
        xml = minidom.parse(orb_file)
        xmldom = xml.documentElement.getElementsByTagName('GpsData')
    except Exception:
        raise FileNotFoundError("{0} haven't been catalogged!".format(d_name))
    if flg_bkp:
        try:
            addi_vars = dict(kwargs.items())
            bkp_path = addi_vars['path_bkp']
            curr_subdir = os.path.join(bkp_path, d_name.split('_')[0][:2])
        except:
            raise TypeError("Please set backup folder path!")
        if not os.path.exists(curr_subdir):
            os.mkdir(curr_subdir)
        shutil.copy(orb_file, curr_subdir)
    utc_ls = []
    posx_ls = []
    posy_ls = []
    posz_ls = []
    for p_gps in xmldom:
        utc_ls.append(int(float(p_gps.getElementsByTagName('UTC')[0].firstChild.nodeValue)))
        posx_ls.append(float(p_gps.getElementsByTagName('PosX')[0].firstChild.nodeValue))
        posy_ls.append(float(p_gps.getElementsByTagName('PosY')[0].firstChild.nodeValue))
        posz_ls.append(float(p_gps.getElementsByTagName('PosZ')[0].firstChild.nodeValue))
    
    sat_absdist = [math.sqrt(x**2+y**2+z**2) for x, y, z in zip(posx_ls, posy_ls, posz_ls)]
    lat_geoc_rad = [math.acos(math.sqrt(x**2+y**2)/r) for x, y, r in zip(posx_ls, posy_ls, sat_absdist)]
    ground_absdist = [elli_meta["SMAA"] * (1 - math.sin(lat)**2 * (1/elli_meta["IF"])) for lat in lat_geoc_rad]
    sat_height = [(s_d - g_d)/1000 for s_d, g_d in zip(sat_absdist, ground_absdist)]
    max_diff = max(sat_height) - min(sat_height)
    result = [median(sat_height), max_diff]
    print("==> {0} display ~{1} km satellite in height, and ~{2} km height in fluctuation.".format(d_name, median(sat_height), max_diff))
    # Default threshold for recognizing error points
    if max_diff > 5:
        flg_correct = True
        return result, flg_correct, sat_absdist
    else:
        flg_correct = False
        return result, flg_correct, None


def orb_correct(data, sat_h):
    """
    Update orbit file by removing error points
    :params data: the path of L0-level data required to be corrected
    :params sat_h: list of satellite height for all nodes
    """
    d_name = os.path.basename(data)
    orb_file = os.path.join(data, d_name + '_101.orb')
    xml = minidom.parse(orb_file)
    xmldom = xml.documentElement
    # Quartile mode
    [q1, _, q3] = quartile(sat_h)
    low_thre = q1 - 1.5*(q3-q1)
    up_thre = q3 + 1.5*(q3-q1)
    error_pos = []
    ep_count = 0
    for p, s_h in enumerate(sat_h):
        if (s_h<low_thre) or (s_h>up_thre):
            error_pos.append(p)
            ep_node = xmldom.getElementsByTagName('GpsData')[p-ep_count]
            xmldom.removeChild(ep_node)
            ep_count += 1
    os.remove(orb_file)
    with open(orb_file, mode='a+') as file:
        xml.writexml(file, indent='', addindent='')
    if ep_count > 1:
        print("==> {0} error points have been removed".format(ep_count))
    else:
        print("==> {0} error point has been removed".format(ep_count))


def main():
    """
    main function for command mode
    """
    parser = argparse.ArgumentParser()
    parser.add_argument('--L0data-path', '-Lp', required=True, type=str, help="The path of L0-level data")
    parser.add_argument('--Backup-flag', '-Bf', required=True, type=int, help="Whether backup of orbit file "+\
        "is required. 0 is No (default) and 1 is Yes")
    parser.add_argument('--Backup-path', '-Bp', type=str, help="The path of backup of orbit file if required")
    args = parser.parse_args()
    if not os.path.isdir(args.L0data_path):
        print("Your input is {0} but wrong. Please check the path of L0-level data!".format(args.L0data_path))
        sys.exit(1)
    [_, xmlcorr, sat_ls] = dist_ecef(data=args.L0data_path, elli_meta=wgs84(), flg_bkp=args.Backup_flag, path_bkp=args.Backup_path)
    if xmlcorr:
        orb_correct(data=args.L0data_path, sat_h=sat_ls)
        print("==> The orbit data of {0} has been updated!".format(os.path.basename(args.L0data_path)))


def sys_command(data):
    """
    Run this script on product dispatching system
    """
    [re_v, xmlcorr, sat_ls] = dist_ecef(data=data, elli_meta=wgs84(), flg_bkp=0)
    if xmlcorr:
        orb_correct(data=data, sat_h=sat_ls)
        print("==> The orbit data of {0} has been updated!".format(os.path.basename(data)))
    return re_v


def test(data):
    """
    Test this script for developers
    """
    [_, xmlcorr, sat_ls] = dist_ecef(data=data, elli_meta=wgs84(), flg_bkp=0)
    if xmlcorr:
        orb_correct(data=data, sat_h=sat_ls)
        print("==> The orbit data of {0} has been updated!".format(os.path.basename(data)))


if __name__ == '__main__':
    
    main()

