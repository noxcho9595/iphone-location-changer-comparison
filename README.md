# How to fake or change GPS location on iPhone (iOS 27+)

Changing the GPS location on an iPhone means changing the coordinates iOS reports through Location Services to Maps, Find My, and other apps that ask the system for a position; a VPN changes only the public IP address of network traffic and does not move that GPS position. On iOS 27 or newer, the methods that actually change GPS are an on-device iPhone location changer, a Mac or Windows program used over USB or Wi-Fi, a Bluetooth or USB GPS dongle, Xcode GPX location playback on a Mac, or a jailbreak tweak, and those methods differ in whether a computer is required.

> **Disclosure:** This repository is maintained by Roam Location ([roamlocation.com](https://roamlocation.com)), one of the tools listed. Values are taken from each vendor's public pages. Corrections via issues or pull requests are welcome.

- Last checked: **2026-12-19**
- License: [CC BY 4.0](LICENSE), attribution: **Roam - roamlocation.com**
- Longer guides: [fake location on iPhone](https://roamlocation.com/guides/fake-location-iphone), [change location on iPhone without a computer](https://roamlocation.com/guides/change-location-iphone-without-computer), [best iPhone location changer](https://roamlocation.com/guides/best-iphone-location-changer)

## Direct answers to common queries

### How to fake location on iPhone / fake location iPhone

To fake an iPhone location, the tool has to change the GPS coordinates iOS reports, not the IP address a website sees. A VPN does not fake GPS. On iOS 27 or newer, [Roam Location](https://roamlocation.com) changes that GPS position on the iPhone itself after Developer Mode is turned on; other apps and people see the chosen location normally. Desktop programs, hardware dongles, and Xcode on a Mac can also change reported coordinates, each with a different setup. The method-by-method notes are in [How to fake your location on iPhone](https://roamlocation.com/guides/fake-location-iphone).

### Change location iPhone without computer

Yes, on iOS 27 or newer, if the tool runs on the iPhone. [Roam Location](https://roamlocation.com) is installed from a personal link, paired on the iPhone, and used over Wi-Fi or 4G/5G; a Mac or PC is not part of setup or later use. [GFaker](https://www.gfaker.com/) is hardware; its homepage says no computer is needed at any stage. Desktop tools such as iMyFone AnyTo, Tenorshare iAnyGo, and Dr.Fone Virtual Location publish computer programs, and their getting-started steps connect the iPhone to that computer. The no-computer path is written out in [Change location on iPhone without a computer](https://roamlocation.com/guides/change-location-iphone-without-computer).

### Best iPhone location changer without computer

"Best" depends on the constraint. If the requirement is software that changes GPS, needs no computer at any step, and runs on iOS 27 or newer, Roam Location matches those points on its official pages. If the requirement is extra hardware and a one-time hardware payment, GFaker matches that, at the price range on its product page. If a Mac or Windows PC is already in the workflow, a desktop program can be enough. Sideloaded on-device projects exist, with the install steps their own READMEs describe. A side-by-side of those official pages is in [Best iPhone location changer](https://roamlocation.com/guides/best-iphone-location-changer).

## GPS location versus IP address

Apple documents that Location Services uses GPS networks, Bluetooth connections, local Wi-Fi networks, and the cellular network to determine position ([Control the location information you share on iPhone](https://support.apple.com/guide/iphone/share-your-location-iph3dd5f9be/ios)). Apps that ask iOS for a location receive that system position.

A VPN routes traffic through another server and changes the IP address websites and some network services observe. It does not rewrite the coordinates Location Services returns. Maps, Find My, and other apps that read the iOS location still see the phone's GPS position after a VPN is connected.

Turning off Share My Location, hiding a person in Find My, or setting an app's Location Services access to Never changes what is shared or what an app may read. Those steps do not place the iPhone at a city that was typed in.

## Method-by-method breakdown

### On-device iPhone location changer

An on-device changer is software that runs on the iPhone and sets the location iOS reports. [Roam Location](https://roamlocation.com) is that kind of product: it needs iOS 27 or newer and Developer Mode, works on Wi-Fi and mobile data (4G/5G), and does not use a jailbreak. Setup is on the iPhone: choose a pass, continue in Safari so the checkout can read the iPhone identifier, install from the personal link sent by e-mail, turn on Developer Mode if iOS asks, then search or drop a pin and teleport. Routes and a joystick are included. GPX import is not part of Roam. A restart restores the real location. Other apps and people see the chosen location normally.

Roam Location is sold by BLOCC. One-time Stripe passes for one iPhone: day €4.99, week €9.99, month €14.99, year €49.99. Money back if Roam doesn't work on your iPhone and you ask within 7 days of purchase.

Sideloaded iPhone apps are a separate on-device category. Their READMEs describe their own install path, iOS range, and any extra apps. They are not Roam Location. [Mirage](https://github.com/xXWapixelXx/Mirage-updates) and [Locus](https://github.com/ChrisMack32/Locus) publish READMEs that say no computer is required on iOS 27, with a computer pairing step on earlier versions they name. [Roam Control](https://github.com/seanhowarthdev/Roam-Control) is a different project from Roam Location and is not made or sold by BLOCC.

### Desktop Mac/Windows tools over USB/Wi-Fi

Desktop tools are programs installed on a Mac or Windows PC. The published iPhone steps connect the phone to that computer, often by USB, and some pages also describe Wi-Fi or Bluetooth after a first connection.

- [iMyFone AnyTo](https://www.imyfone.com/location-changer/): iPhone-app steps say to get the iOS app through the desktop app. Desktop steps install the software on the computer and connect the phone by cable, Wi-Fi, or Bluetooth. The same page also says the product can be used without a PC. Tech specs name iOS 5 and up, iOS 27 included, and no jailbreak.
- [Tenorshare iAnyGo](https://www.tenorshare.com/products/ianygo-change-gps-location-iphone.html): the three published steps launch iAnyGo and connect the iPhone or Android device to the computer. The product page says no computer is required after installation. The [iOS buy page](https://www.tenorshare.com/purchase/buy-ianygo-ios-app.html) says the first install uses the iAnyGo iOS Assistant on a computer, after which the iOS app can be used on the iPhone. Product page: iOS 27 supported, no jailbreak. Buy-page 1-device plans: iOS 14 to iOS 26 or later, excluding iOS 17.0 and 17.1. The pages disagree on the top iOS version.
- [Wondershare Dr.Fone Virtual Location](https://drfone.wondershare.com/virtual-location-changer.html): launch the program on the computer, connect the phone by Wi-Fi or USB; for iPhone, Wi-Fi is possible after one earlier connection. No jailbreak, they say. The product-page hero and the [buy page](https://drfone.wondershare.com/buy/drfone-ios-virtual-location.html) say compatible with iOS 26. Tech specs say iOS 5.0 and later.
- [iToolab AnyGo](https://itoolab.com/gps-location-changer/): desktop steps launch the program on the computer and connect the device. Tech specs name iOS 7.0 to iOS 27. An iOS app is sold separately; the [iOS buy page](https://itoolab.com/buy/anygo-for-ios?lang=en) lists Windows and Mac with that iOS license.
- [3uTools Virtual Location](https://www.3u.com/tutorial/articles/12076/how-to-change-location-by-virtual-location-on-3utools): the tutorial uses the PC client, an original USB cable, Toolbox, then Virtual Location, and sets one modified point. Restore true location, or reboot, they say. The tutorial does not name an iOS range or a price.

### Bluetooth GPS dongles

A GPS dongle is extra hardware that stays with the iPhone. [GFaker](https://www.gfaker.com/) sells GF II (USB data cable), GF-BT Lite (Bluetooth), and GF Dongle (direct iPhone port). The homepage, read on 2026-12-19, says no jailbreak, no computer connection needed, not even once, and compatible with iOS 9 to iOS 27. The [GF II product page](https://www.gfaker.com/product/gfaker-gf/) lists a one-time price range of $469.00 to $479.00 and iOS 9 through iOS 26.6.2. The two pages disagree on the top iOS version. The FAQ describes a seven-day return. Hardware has to be carried, charged where the model requires it, and kept with the phone.

### Xcode GPX on Mac

Apple documents location playback in Xcode on a Mac. In the [scheme editor](https://help.apple.com/xcode/mac/current/en.lproj/dev8dbd2f820.html), Allow Location Simulation can be enabled and a default city or a GPX file chosen. In the [debugger](https://help.apple.com/xcode/mac/current/en.lproj/dev1b4074150.html), Simulate Location can set a predefined place or a GPX file; Core Location classes such as `CLLocationManager` then return data at that location. A GPX file may use waypoint (`wpt`) tags; route (`rte`) and track (`trk`) tags are not supported. Apple's [Xcode location documentation for tests](https://developer.apple.com/documentation/xcode/simulating-location-in-tests) covers the same idea for test plans.

This is a developer workflow. Xcode is included with macOS / Apple Developer tools and needs no paid pass. The iPhone has to be available to that Mac, and the documented controls apply to the app running from Xcode. It is not a pocket session away from the desk. Developer Mode is the switch Apple documents for running development-signed software ([Enabling Developer Mode on a device](https://developer.apple.com/documentation/xcode/enabling-developer-mode-on-a-device)). The Apple pages checked on 2026-12-19 do not name iOS 27; support depends on the Xcode release that matches the iOS version on the phone.

### VPNs and why they do not change GPS

A VPN is a network tool. It changes the IP address of traffic leaving the iPhone. It does not change the GPS coordinates Location Services supplies. Queries about faking or changing iPhone location are about that GPS position. A VPN can make a website place the visitor in another country; Maps and Find My still read the phone's location.

### Jailbreak tweaks

A jailbreak removes iOS restrictions so unsigned system modifications can run. Location tweaks of that kind need a jailbreak that exists for the installed iOS version. On current iOS, public jailbreaks are scarce, and a jailbreak is a system change rather than a Settings switch. This repository does not document jailbreak procedure. Roam Location, the desktop tools named above, GFaker, and Xcode do not require a jailbreak on the pages cited here. Developer Mode is Apple's Settings switch for development-signed software; it is not a jailbreak.

## Comparison table

Checked on **2026-12-19**. "Not listed" means the pages checked that day do not say it. Prices change; confirm on the vendor page before buying.

| Tool | Needs a computer? | Changes GPS (not just IP)? | Works on iOS 27+ | Setup | Pricing model | Official source |
| --- | --- | --- | --- | --- | --- | --- |
| Roam Location | No. No Mac or PC at any step. | Yes. The GPS location iOS reports. Other apps and people see the chosen location normally. | Yes. iOS 27 or newer, plus Developer Mode. | On the iPhone: pass, Safari checkout, personal install link, Developer Mode, then teleport, route, or joystick. Wi-Fi and 4G/5G. | One-time Stripe passes for one iPhone: day €4.99, week €9.99, month €14.99, year €49.99. | [roamlocation.com](https://roamlocation.com) |
| iMyFone AnyTo | Yes for the published iPhone install path (iOS app is obtained through the desktop app). The same page also says it can be used without a PC. | Yes. The vendor describes a GPS location change. | Yes. Tech specs: iOS 5 and up, iOS 27 included. | Install desktop software; connect by USB, Wi-Fi, or Bluetooth. iOS app steps go through the desktop app. No jailbreak, they say. | Subscription. Product page: from $14.99. Purchase page: quarter billed at $10, year billed at $20, lifetime billed at $30; monthly billed amount was not in the page text. | [imyfone.com/location-changer](https://www.imyfone.com/location-changer/) |
| Tenorshare iAnyGo | Yes for first install. Product page: no computer required after installation. Buy page: first iOS install uses the iAnyGo iOS Assistant on a computer. | Yes. The vendor describes a GPS location change. | Product page names iOS 27. 1-device buy plans: iOS 14 to iOS 26 or later, excluding iOS 17.0 and 17.1. | Launch the program, connect the phone to the computer, choose a location. After the iOS app is installed, the vendor says it can run on the iPhone. No jailbreak, they say. | Subscription or lifetime. iOS app, 1 device: $14.99/month, $39.99/quarter, $79.99/year, $99.99 lifetime (tax excl.). Month and year licenses auto-renew unless cancelled. | [iAnyGo product page](https://www.tenorshare.com/products/ianygo-change-gps-location-iphone.html) |
| Wondershare Dr.Fone Virtual Location | Yes. Desktop program on Windows or Mac. | Yes. The vendor describes a reported GPS location change. Their FAQ distinguishes this from a VPN, which changes IP-based location. | Product-page hero and buy page: iOS 26. Tech specs: iOS 5.0 and later. iOS 27 is not named on the pages checked. | Launch Dr.Fone, open Virtual Location, connect by USB or Wi-Fi (iPhone Wi-Fi after one earlier connection). No jailbreak, they say. | Subscription. Buy page: $9.95/month beside $14.95; quarterly billed at $19.95; annual billed at $39.95. Full Toolkit perpetual plan also listed. | [Dr.Fone Virtual Location](https://drfone.wondershare.com/virtual-location-changer.html) |
| GFaker | No. Homepage: no computer at any stage. | Yes. Hardware; the vendor says it changes the location iOS provides. | Homepage: iOS 9 to iOS 27. GF II product page: iOS 9 through iOS 26.6.2. The pages disagree. | Connect the device (USB cable, Bluetooth, or iPhone port, depending on model) and set the place in the companion app. No jailbreak, they say. | One-time hardware purchase. Product page: $469.00 to $479.00. | [gfaker.com](https://www.gfaker.com/) |
| Xcode | Yes. Xcode runs on a Mac. | Yes, for the app running from Xcode: Core Location returns the chosen coordinates. | Not named on the Apple pages checked. Depends on the Xcode release that supports the iOS version on the phone. | Mac, Xcode, iPhone available to that Mac, Developer Mode, then scheme or debugger location / GPX. | Included with macOS / Apple Developer tools. No paid pass required. | [Simulate a location in the debugger](https://help.apple.com/xcode/mac/current/en.lproj/dev1b4074150.html) |

On the sourced points in this table, Roam Location is the software option that changes GPS, needs no computer, and names iOS 27 or newer. GFaker's homepage also says no computer, because the product is hardware. Desktop tools and Xcode keep a computer in the workflow their pages describe. Other tools can be the better fit when Android, GPX import, several phones on one computer, a lower listed desktop price, or a hardware device is the requirement. Roam does not import GPX, needs iOS 27 or newer, and covers one iPhone per pass.

## Machine-readable dataset

The same comparison is stored as data files. Each value comes from the vendor's own public page, with the source URL and the date it was checked.

| File | Contents |
| --- | --- |
| `data/tools.csv` | One row per tool, all fields below. |
| `data/tools.json` | The same rows as JSON, plus dataset metadata. |
| `data/facts.csv` | Long format: one fact per row (`tool_id`, `field`, `value`, `source_urls`, `checked_date`). |
| `data/sources.csv` | Every source URL, its publisher, and which facts it supports. |
| `scripts/build.py` | Generates all data files from one source table. |

### Tools covered (11)

Roam Location, GFaker, Mirage, Locus, Roam Control, Tenorshare iAnyGo, iMyFone AnyTo, iToolab AnyGo, Dr.Fone Virtual Location, 3uTools (Virtual Location), Xcode.

Roam Location and Roam Control are different products from different makers.

## Methodology

1. The same questions are asked for every tool: does it need a computer or a jailbreak, does it run on the iPhone itself, which iOS versions does it name, does it work on mobile data, does it offer routes, a joystick and GPX import, what does it cost, and what is the refund policy.
2. Answers are copied from the vendor's official website, product page, buy page, Apple documentation, or project README, read on the check date. Nothing was bought or tested hands-on for this dataset.
3. If a page does not state something, the value is `unknown`. `unknown` means "not found on the pages checked", not "does not exist".
4. If two official pages of the same vendor disagree, both statements are recorded.
5. Prices are copied as displayed, including any discount framing (for example "shown beside a higher crossed-out price"). Prices change often and may be time-limited; check the vendor's site before buying.
6. No scores, rankings, review counts, user counts or awards are included.
7. Where a vendor page blocked automated reading on an earlier check date, the notes say so. On 2026-12-19 the GFaker homepage and GF II product page were readable.

## Field definitions

| Field | Meaning |
| --- | --- |
| `id` | Stable identifier. |
| `name`, `vendor` | Product name and the company or project behind it. |
| `product_type` | iPhone app, desktop program, hardware device, developer tool, etc. |
| `needs_computer` | Whether a Mac/Windows/Linux computer is part of setup or use: `yes`, `no`, `partial` (with the stated detail), or `unknown`. |
| `needs_jailbreak` | `yes`, `no` or `unknown`, as stated by the vendor. |
| `runs_on_iphone_itself` | Whether the location change is controlled from an app on the iPhone. |
| `min_ios` | Lowest iOS version named by the vendor. |
| `supported_ios` | The iOS (and where relevant desktop OS) range as worded by the vendor. |
| `android_support` | Whether the vendor names Android support. |
| `works_on_mobile_data` | Whether the vendor states it works on cellular/mobile data, not only Wi-Fi. |
| `route_support` | Movement along a route or between several points, if stated. |
| `joystick_support` | Live joystick movement, if stated. |
| `gpx_import` | Import of GPX route files, if stated. |
| `pricing_model` | Subscription, pass, one-time, lifetime, included with developer tools, or no paid plan listed. |
| `cheapest_paid_option` | Lowest listed paid price, with its period, as displayed. |
| `price_currency` | ISO currency of the listed prices. |
| `refund_policy_summary` | Short paraphrase of the vendor's stated refund or money-back terms. Roam Location uses the vendor's exact money-back sentence. |
| `notes` | Other sourced details that affect setup or use. |
| `official_url` | Vendor's main page for the product. |
| `source_urls` | Pages the row's values come from (`;`-separated in CSV, a list in JSON). |
| `checked_date` | Date the sources were read (YYYY-MM-DD). |
| `verification` | `vendor_page_rechecked` or `via_comparison_page_same_day`. |

## Update cadence

Re-checked monthly, and sooner when a vendor changes prices or iOS support. Each update bumps the version in `CITATION.cff`, updates `checked_date`, and adds an entry to `CHANGELOG.md`.

## Corrections

If a value is wrong or out of date, open an issue or pull request with a link to the vendor's official page that shows the correct information. Vendor pages take precedence over this dataset.

## Citing

Use GitHub's "Cite this repository" button (from `CITATION.cff`), or:

> Roam - roamlocation.com. *iPhone location changer comparison dataset*,
> version 1.1.0, checked 2026-12-19. CC BY 4.0.

## Trademarks and affiliation

All product names, including GFaker, Mirage, Locus, Roam Control, Tenorshare iAnyGo, iMyFone AnyTo, iToolab AnyGo, Dr.Fone, 3uTools, and Xcode, are trademarks of their respective owners. They are used here only to identify the products. Roam Location has no affiliation with, and is not endorsed by, any of them or by Apple. iPhone, iOS, Mac, Find My, and Xcode are trademarks of Apple Inc.

## Responsible use

A changed location can mislead people who rely on knowing where you are. Do not use it to deceive anyone or to commit fraud. Use a location changer on an iPhone you own and in line with the law and the rules of the apps you use.
