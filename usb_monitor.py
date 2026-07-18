from fastapi import APIRouter
import psutil

router = APIRouter()

@router.get("/usb-status")
def usb_status():

    devices = []

    partitions = psutil.disk_partitions()

    for p in partitions:

        if "removable" in p.opts.lower():

            devices.append({

                "device": p.device,

                "mount": p.mountpoint,

                "filesystem": p.fstype,

                "status": "Connected"

            })

    if len(devices) == 0:

        return {

            "connected": False,

            "message": "No USB Device Connected"

        }

    return {

        "connected": True,

        "devices": devices

    }