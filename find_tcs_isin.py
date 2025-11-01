"""
Find TCS ISIN from listSecurities
"""
from bse import BSE

with BSE(download_folder='./') as bse:
    print("Searching for TCS in securities list...")

    securities = bse.listSecurities()

    # Try different approaches to find TCS
    for sec in securities:
        scrip_cd = str(sec.get('SCRIP_CD', ''))
        scrip_name = str(sec.get('Scrip_Name', '')).upper()
        scrip_id = str(sec.get('scrip_id', '')).upper()

        # Check if this is TCS
        if scrip_cd == '532540' or 'TATA CONSULTANCY' in scrip_name or scrip_id == 'TCS':
            print("\nFOUND TCS!")
            print(f"SCRIP_CD: {sec.get('SCRIP_CD')}")
            print(f"Scrip_Name: {sec.get('Scrip_Name')}")
            print(f"scrip_id: {sec.get('scrip_id')}")
            print(f"ISIN_NUMBER: {sec.get('ISIN_NUMBER')}")
            print(f"Issuer_Name: {sec.get('Issuer_Name')}")
            print(f"Face Value: {sec.get('FACE_VALUE')}")
            print(f"Market Cap: {sec.get('Mktcap')}")
            break
    else:
        print("TCS not found in the list")
        print(f"Total securities: {len(securities)}")
