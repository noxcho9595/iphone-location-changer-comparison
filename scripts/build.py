#!/usr/bin/env python3
"""Builds data/tools.csv, data/tools.json, data/facts.csv and data/sources.csv
from the single source of truth in this file (TOOLS + SOURCES).
Every value in TOOLS is traceable to a source id in SOURCES."""
import csv, json, pathlib

CHECKED = "2026-12-19"
ROOT = pathlib.Path(__file__).resolve().parent.parent
HUB = "https://roamlocation.com/guides/best-iphone-location-changer"
ROAM_REFUND = "Money back if Roam doesn't work on your iPhone and you ask within 7 days of purchase."

# id: (url, publisher, type, supports)
SOURCES = {
 "roam-home": ("https://roamlocation.com/", "Roam (BLOCC)", "vendor_official",
   "Roam Location: no computer, no jailbreak, iOS 27 or newer, Developer Mode, Wi-Fi and mobile data (4G/5G), routes and joystick, restart restores real location, one-time Stripe passes EUR 4.99 / 9.99 / 14.99 / 49.99, money-back sentence"),
 "roam-terms": ("https://roamlocation.com/terms", "Roam (BLOCC)", "vendor_official",
   "Roam Location: pass lengths 1, 7, 30 or 365 days; iOS 27 or newer and Developer Mode; money-back sentence"),
 "roam-hub": (HUB, "Roam (BLOCC)", "comparison_page",
   "Roam comparison hub: Roam GPX import not included; one-to-one notes for listed tools"),
 "roam-without-computer": ("https://roamlocation.com/guides/change-location-iphone-without-computer", "Roam (BLOCC)", "guide",
   "VPN changes IP not GPS; on-device vs desktop vs dongle vs Xcode; Roam needs no Mac or PC"),
 "roam-fake-location": ("https://roamlocation.com/guides/fake-location-iphone", "Roam (BLOCC)", "guide",
   "How to fake GPS on iPhone; VPN does not fake GPS; Xcode is the Mac developer route"),
 "gfaker-home": ("https://www.gfaker.com/", "GFaker", "vendor_official",
   "GFaker: hardware, no computer, no jailbreak, iOS 9 to iOS 27, single-spot and multi-spot movement, one-time payment, seven-day return"),
 "gfaker-gf2": ("https://www.gfaker.com/product/gfaker-gf/", "GFaker", "vendor_official",
   "GFaker GF II: $469.00 to $479.00, iOS 9 through iOS 26.6.2, no computer, no jailbreak"),
 "mirage-readme": ("https://github.com/xXWapixelXx/Mirage-updates", "Mirage project (GitHub)", "project_readme",
   "Mirage: iOS 18 to 27, no computer on iOS 27, one-time computer pairing step on iOS 18-26, joystick, routes, GPX import/export, mobile data, sideloaded, invite-only, README says the app needs no purchase and sponsorship unlocks nothing"),
 "locus-readme": ("https://github.com/ChrisMack32/Locus", "Locus project (GitHub)", "project_readme",
   "Locus: open source (MIT), needs no purchase, on-device pairing on iOS 27, RPPairing file once on iOS 18-26, LocalDevVPN, joystick, routes on roads, draw a path, GPX import/export, start on Wi-Fi then can continue on cellular"),
 "roamcontrol-readme": ("https://github.com/seanhowarthdev/Roam-Control", "Roam Control project (GitHub)", "project_readme",
   "Roam Control: requires iOS 27+, on-device pairing, LocalDevVPN for Wi-Fi and mobile data, fixed location, routes, joystick, GPX import/export, independent sideloading, source not publicly distributed, no price stated"),
 "ianygo-product": ("https://www.tenorshare.com/products/ianygo-change-gps-location-iphone.html", "Tenorshare", "vendor_official",
   "iAnyGo: no jailbreak/root, iOS 27 named, Android 4 to 17, joystick, routes up to 99 points, GPX, no computer required after installation, 1-hour evaluation named on the product page"),
 "ianygo-buy": ("https://www.tenorshare.com/purchase/buy-ianygo-ios-app.html", "Tenorshare", "vendor_official",
   "iAnyGo iOS app: $14.99/month for 1 iOS device (tax excl.), quarter/year/lifetime plans, first install uses iAnyGo iOS Assistant on a computer, 1-device plans iOS 14 to iOS 26 or later excluding 17.0 and 17.1, 30-day money-back if there is no solution after they analyse the problem"),
 "anyto-product": ("https://www.imyfone.com/location-changer/", "iMyFone", "vendor_official",
   "AnyTo: from $14.99, no jailbreak/root, iOS 5 and up (iOS 27 included), Android 6.0 and up (Android 17 included), Windows 7-11, macOS 10.9-14, joystick, routes, GPX, iOS app obtained through the desktop app, page also says without a PC"),
 "anyto-buy": ("https://www.imyfone.com/location-changer/purchase/", "iMyFone", "vendor_official",
   "AnyTo: quarter billed at $10, year billed at $20, lifetime billed at $30, monthly billed amount not in page text, cancel anytime, 30-day money back if they cannot help solve the technical problems"),
 "anygo-product": ("https://itoolab.com/gps-location-changer/", "iToolab", "vendor_official",
   "AnyGo: desktop $9.95/month shown beside $19.95, iOS app $19.95/month, Android app $14.95/month, iOS 7.0 - iOS 27, Android 7.0 - 17, no jailbreak/root, joystick, routes, GPX, desktop steps connect the device to the computer"),
 "anygo-buy": ("https://itoolab.com/buy/anygo-for-ios?lang=en", "iToolab", "vendor_official",
   "AnyGo for iOS: 1 month $19.95, quarter $39.95, year $79.95, lifetime $83.97 shown beside $119.95 (tax excl.), 5 iOS devices, Windows and Mac included with the iOS license, 30-day money-back"),
 "drfone-product": ("https://drfone.wondershare.com/virtual-location-changer.html", "Wondershare", "vendor_official",
   "Dr.Fone Virtual Location: computer program, Wi-Fi/USB connection (iPhone Wi-Fi after one connection), no jailbreak/root, product-page hero iOS 26 and Android 16, tech specs iOS 5.0 and later, joystick, multi-stop routes, GPX, FAQ distinguishes GPS change from a VPN"),
 "drfone-buy": ("https://drfone.wondershare.com/buy/drfone-ios-virtual-location.html", "Wondershare", "vendor_official",
   "Dr.Fone Virtual Location: monthly $9.95 beside $14.95, quarterly billed at $19.95, annually billed at $39.95, plans list iOS 26 and Android 16, up to a 7-day money-back, 2-hour evaluation build described on the buy page"),
 "3u-home": ("https://www.3u.com/", "3uTools", "vendor_official",
   "3uTools: computer program (PC client) for iPhone management"),
 "3u-tutorial": ("https://www.3u.com/tutorial/articles/12076/how-to-change-location-by-virtual-location-on-3utools", "3uTools", "vendor_official",
   "3uTools Virtual Location: open the PC client, connect the device via USB cable, Toolbox > Virtual Location, modify one virtual location; no price stated"),
 "xcode-debugger": ("https://help.apple.com/xcode/mac/current/en.lproj/dev1b4074150.html", "Apple", "vendor_official",
   "Xcode debugger: Simulate Location, predefined places or a GPX file, Core Location returns data at that location, wpt supported, rte and trk not supported"),
 "xcode-scheme": ("https://help.apple.com/xcode/mac/current/en.lproj/dev8dbd2f820.html", "Apple", "vendor_official",
   "Xcode scheme editor: Allow Location Simulation, default city or GPX file"),
 "xcode-tests": ("https://developer.apple.com/documentation/xcode/simulating-location-in-tests", "Apple", "vendor_official",
   "Xcode test plans: location playback and GPX journey replay"),
 "apple-developer-mode": ("https://developer.apple.com/documentation/xcode/enabling-developer-mode-on-a-device", "Apple", "vendor_official",
   "Developer Mode: Settings switch for development-signed software, including apps run from Xcode"),
 "apple-location-services": ("https://support.apple.com/guide/iphone/share-your-location-iph3dd5f9be/ios", "Apple", "vendor_official",
   "Location Services uses GPS, Bluetooth, Wi-Fi and cellular networks to determine position"),
}

U = "unknown"
TOOLS = [
 dict(id="roam", name="Roam Location", vendor="BLOCC", product_type="iPhone app",
  needs_computer="no", needs_jailbreak="no", runs_on_iphone_itself="yes",
  min_ios="27", supported_ios="iOS 27 or newer; Developer Mode must be on", android_support="no",
  works_on_mobile_data="yes", route_support="yes", joystick_support="yes", gpx_import="no",
  pricing_model="one-time Stripe pass (1, 7, 30 or 365 days), one iPhone per pass",
  cheapest_paid_option="day 4.99; week 9.99; month 14.99; year 49.99", price_currency="EUR",
  refund_policy_summary=ROAM_REFUND,
  notes="Not on the App Store; installed from a personal link tied to the iPhone. Works on Wi-Fi and 4G/5G. A restart restores the real location. Other apps and people see the chosen location normally. Listed by the dataset maintainer (see README disclosure).",
  official_url="https://roamlocation.com/", sources=["roam-home","roam-terms","roam-hub","roam-without-computer","roam-fake-location"], verification="vendor_page_rechecked"),
 dict(id="gfaker", name="GFaker", vendor="GFaker", product_type="hardware device",
  needs_computer="no", needs_jailbreak="no", runs_on_iphone_itself="no (external hardware device)",
  min_ios="9", supported_ios="Homepage: iOS 9 to iOS 27. GF II product page: iOS 9 through iOS 26.6.2. The pages disagree.", android_support=U,
  works_on_mobile_data=U, route_support="yes", joystick_support=U, gpx_import=U,
  pricing_model="one-time hardware purchase", cheapest_paid_option="469.00 (GF II page range 469.00-479.00; no separate price per model in page text)", price_currency="USD",
  refund_policy_summary="Seven-day return, per their FAQ.",
  notes="Models named on the product page: GF II (USB data cable), GF-BT Lite (Bluetooth), GF Dongle (direct iPhone port). Single-spot and multi-spot movement with a set speed. Homepage and product page were readable on 2026-12-19.",
  official_url="https://www.gfaker.com/", sources=["gfaker-home","gfaker-gf2"], verification="vendor_page_rechecked"),
 dict(id="mirage", name="Mirage", vendor="Mirage project (GitHub)", product_type="sideloaded iPhone app",
  needs_computer="no on iOS 27; one-time computer step on iOS 18-26", needs_jailbreak="no", runs_on_iphone_itself="yes",
  min_ios="18", supported_ios="iOS 18 to 27, tested on iOS 27", android_support=U,
  works_on_mobile_data="yes", route_support="yes", joystick_support="yes", gpx_import="yes",
  pricing_model="no paid plan listed; README says the app needs no purchase and optional sponsorship unlocks nothing", cheapest_paid_option="none listed", price_currency="",
  refund_policy_summary="not applicable (no paid plan listed)",
  notes="Invite-only access per README. Installed by sideloading. GPS override on iOS 27: README says Mirage creates its own pairing file on the phone. Not Roam Location.",
  official_url="https://github.com/xXWapixelXx/Mirage-updates", sources=["mirage-readme"], verification="vendor_page_rechecked"),
 dict(id="locus", name="Locus", vendor="Locus project (GitHub, open source)", product_type="sideloaded iPhone app (open source, MIT)",
  needs_computer="no on iOS 27; pairing file from a computer once on iOS 18-26", needs_jailbreak=U, runs_on_iphone_itself="yes",
  min_ios="18", supported_ios="iOS 27 with on-device pairing; iOS 18-26 with an RPPairing file", android_support=U,
  works_on_mobile_data="yes (start on Wi-Fi first, then the session can continue on cellular)", route_support="yes", joystick_support="yes", gpx_import="yes",
  pricing_model="no paid plan listed; README says open source (MIT) and needs no purchase", cheapest_paid_option="none listed", price_currency="",
  refund_policy_summary="not applicable (no paid plan listed)",
  notes="README says LocalDevVPN is also installed. Prebuilt IPA or build from source. Not Roam Location.",
  official_url="https://github.com/ChrisMack32/Locus", sources=["locus-readme"], verification="vendor_page_rechecked"),
 dict(id="roam-control", name="Roam Control", vendor="Roam Control project (GitHub)", product_type="sideloaded iPhone app (proprietary)",
  needs_computer=U, needs_jailbreak=U, runs_on_iphone_itself="yes",
  min_ios="27", supported_ios="iOS 27+", android_support=U,
  works_on_mobile_data="yes", route_support="yes", joystick_support="yes", gpx_import="yes",
  pricing_model=U, cheapest_paid_option=U, price_currency="",
  refund_policy_summary=U,
  notes="Separate project; not Roam Location and not made or sold by BLOCC. README describes on-device pairing, LocalDevVPN, and independent sideloading. Whether a computer is needed is not stated as a yes or no. Price not stated.",
  official_url="https://github.com/seanhowarthdev/Roam-Control", sources=["roamcontrol-readme"], verification="vendor_page_rechecked"),
 dict(id="tenorshare-ianygo", name="Tenorshare iAnyGo", vendor="Tenorshare", product_type="Windows/Mac program + iOS and Android apps",
  needs_computer="partial: first iOS install uses a computer assistant; product page says no computer required after installation", needs_jailbreak="no", runs_on_iphone_itself="yes, after a computer-assisted install",
  min_ios="14", supported_ios="Product page: iOS 27 supported, versions down through iOS 14. 1-device buy plans: iOS 14 to iOS 26 or later, excluding iOS 17.0 and 17.1.", android_support="yes",
  works_on_mobile_data=U, route_support="yes (up to 99 points)", joystick_support="yes", gpx_import="yes",
  pricing_model="subscription or lifetime", cheapest_paid_option="14.99 per month (iOS app, 1 device, tax excl.)", price_currency="USD",
  refund_policy_summary="30-day money-back if there is no solution after they analyse the problem; see their refund policy.",
  notes="Product page offers a 1-hour evaluation. Desktop plans are priced separately. Buy page: month and year licenses auto-renew unless cancelled; lifetime is a one-time payment.",
  official_url="https://www.tenorshare.com/products/ianygo-change-gps-location-iphone.html", sources=["ianygo-product","ianygo-buy"], verification="vendor_page_rechecked"),
 dict(id="imyfone-anyto", name="iMyFone AnyTo", vendor="iMyFone", product_type="Windows/Mac program + iOS and Android apps",
  needs_computer="partial: iPhone steps get the app through the desktop program; page also says it can be used without a PC", needs_jailbreak="no", runs_on_iphone_itself="yes (iOS app)",
  min_ios="5", supported_ios="iOS 5 and up (iOS 27 included); Windows 7-11, macOS 10.9-14", android_support="yes",
  works_on_mobile_data=U, route_support="yes", joystick_support="yes", gpx_import="yes",
  pricing_model="subscription", cheapest_paid_option="from 14.99 (product page); purchase page: quarter 10, year 20, lifetime 30; monthly billed amount not in page text", price_currency="USD",
  refund_policy_summary="Cancel anytime; 30-day money back if they cannot help solve the technical problem.",
  notes="Desktop steps: install on the computer, connect by USB, Wi-Fi or Bluetooth. iOS app steps: get the iOS app via the desktop app.",
  official_url="https://www.imyfone.com/location-changer/", sources=["anyto-product","anyto-buy"], verification="vendor_page_rechecked"),
 dict(id="itoolab-anygo", name="iToolab AnyGo", vendor="iToolab", product_type="Windows/Mac program + iOS and Android apps",
  needs_computer="yes for desktop steps; an iOS app is sold separately", needs_jailbreak="no", runs_on_iphone_itself="yes (iOS app)",
  min_ios="7.0", supported_ios="iOS 7.0 - iOS 27", android_support="yes",
  works_on_mobile_data=U, route_support="yes", joystick_support="yes", gpx_import="yes",
  pricing_model="subscription or lifetime", cheapest_paid_option="9.95 per month (desktop, shown beside 19.95); iOS app 19.95 per month", price_currency="USD",
  refund_policy_summary="30-day money-back; whole-order refunds within the guarantee period, no partial OS refunds.",
  notes="iOS buy page: 1 month 19.95, quarter 39.95, year 79.95, lifetime 83.97 shown beside 119.95 (tax excl.), 5 iOS devices, Windows and Mac included with the iOS license.",
  official_url="https://itoolab.com/gps-location-changer/", sources=["anygo-product","anygo-buy"], verification="vendor_page_rechecked"),
 dict(id="drfone-virtual-location", name="Dr.Fone Virtual Location", vendor="Wondershare", product_type="Windows/Mac program",
  needs_computer="yes", needs_jailbreak="no", runs_on_iphone_itself="no (desktop connection described for iPhone)",
  min_ios="5.0", supported_ios="Product-page hero and buy page: iOS 26. Tech specs: iOS 5.0 and later. iOS 27 is not named on the pages checked.", android_support="yes",
  works_on_mobile_data=U, route_support="yes", joystick_support="yes", gpx_import="yes",
  pricing_model="subscription or perpetual (Full Toolkit)", cheapest_paid_option="9.95 per month (monthly plan, shown beside 14.95)", price_currency="USD",
  refund_policy_summary="Up to a 7-day money-back, under the circumstances they accept.",
  notes="iPhone connects by USB, or by Wi-Fi after one earlier connection. Buy page describes a 2-hour evaluation build. Quarterly billed at 19.95; annual billed at 39.95.",
  official_url="https://drfone.wondershare.com/virtual-location-changer.html", sources=["drfone-product","drfone-buy"], verification="vendor_page_rechecked"),
 dict(id="3utools", name="3uTools (Virtual Location)", vendor="3uTools", product_type="computer program (iPhone management)",
  needs_computer="yes", needs_jailbreak=U, runs_on_iphone_itself="no",
  min_ios=U, supported_ios=U, android_support=U,
  works_on_mobile_data=U, route_support=U, joystick_support=U, gpx_import=U,
  pricing_model=U, cheapest_paid_option="not listed on the pages checked", price_currency="",
  refund_policy_summary=U,
  notes="Tutorial: open the PC client, connect via USB cable, Toolbox > Virtual Location, set one modified location. Restore true location or reboot, they say.",
  official_url="https://www.3u.com/", sources=["3u-home","3u-tutorial"], verification="vendor_page_rechecked"),
 dict(id="xcode", name="Xcode", vendor="Apple", product_type="Mac developer tool",
  needs_computer="yes (Mac)", needs_jailbreak="no", runs_on_iphone_itself="no (controlled from Xcode on a Mac)",
  min_ios=U, supported_ios="Apple documents Core Location playback in the Xcode debugger, scheme editor and test plans; iOS support depends on the Xcode release. iOS 27 is not named on the pages checked.", android_support="no",
  works_on_mobile_data=U, route_support="yes (GPX waypoints with optional time elements)", joystick_support="no", gpx_import="yes",
  pricing_model="Mac App Store download (Apple Developer tools, zero cost)", cheapest_paid_option="none listed", price_currency="",
  refund_policy_summary="not applicable (Mac App Store download, zero cost)",
  notes="Developer workflow. The iPhone must be available to the Mac. Documented controls apply to the app running from Xcode. GPX route and track tags are not supported; waypoint tags are. Developer Mode is Apple's switch for development-signed software.",
  official_url="https://help.apple.com/xcode/mac/current/en.lproj/dev1b4074150.html", sources=["xcode-debugger","xcode-scheme","xcode-tests","apple-developer-mode"], verification="vendor_page_rechecked"),
]

FIELDS = ["id","name","vendor","product_type","needs_computer","needs_jailbreak","runs_on_iphone_itself",
 "min_ios","supported_ios","android_support","works_on_mobile_data","route_support","joystick_support","gpx_import",
 "pricing_model","cheapest_paid_option","price_currency","refund_policy_summary","notes",
 "official_url","source_urls","checked_date","verification"]
FACT_FIELDS = FIELDS[4:18]

def main():
    rows=[]
    for t in TOOLS:
        assert all(s in SOURCES for s in t["sources"]), t["id"]
        r={k:t.get(k,"") for k in FIELDS}
        r["source_urls"]=" ; ".join(SOURCES[s][0] for s in t["sources"])
        r["checked_date"]=CHECKED
        rows.append(r)
    d=ROOT/"data"
    with open(d/"tools.csv","w",newline="") as f:
        w=csv.DictWriter(f,FIELDS); w.writeheader(); w.writerows(rows)
    out=[]
    for t,r in zip(TOOLS,rows):
        o={k:r[k] for k in FIELDS if k not in ("source_urls",)}
        o["source_urls"]=[SOURCES[s][0] for s in t["sources"]]
        out.append(o)
    meta={"name":"iPhone location changer comparison","version":"1.1.0","checked_date":CHECKED,
          "license":"CC-BY-4.0","attribution":"Roam - roamlocation.com","made_by":"Roam Location (roamlocation.com), one of the tools listed",
          "comparison_hub":HUB,"tools":out}
    (d/"tools.json").write_text(json.dumps(meta,indent=2,ensure_ascii=False)+"\n")
    with open(d/"facts.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow(["tool_id","field","value","source_urls","checked_date"])
        for t,r in zip(TOOLS,rows):
            for k in FACT_FIELDS:
                w.writerow([t["id"],k,r[k],r["source_urls"],CHECKED])
    with open(d/"sources.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow(["source_id","url","publisher","source_type","supports","used_by_tool_ids","checked_date"])
        for sid,(url,pub,typ,sup) in SOURCES.items():
            used=",".join(t["id"] for t in TOOLS if sid in t["sources"])
            w.writerow([sid,url,pub,typ,sup,used,CHECKED])
    print(len(rows),"tools,",len(SOURCES),"sources")
main()
