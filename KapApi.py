import requests
import json
import os
from pathlib import Path
from typing import Any, Dict, Optional
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv


URL = {
       "root_url":"https://apigwdev.mkk.com.tr/api/",
       "/disclosures":"https://apigwdev.mkk.com.tr/api/vyk/disclosures",
       "/disclosureDetail":"https://apigwdev.mkk.com.tr/api/vyk/disclosureDetail",
       "/downloadAttachment":"https://apigwdev.mkk.com.tr/api/vyk/downloadAttachment",
       "/lastDisclosureIndex":"https://apigwdev.mkk.com.tr/api/vyk/lastDisclosureIndex",
       "/members":"https://apigwdev.mkk.com.tr/api/vyk/members",
       "/funds":"https://apigwdev.mkk.com.tr/api/vyk/funds",
       "/fundDetail":"https://apigwdev.mkk.com.tr/api/vyk/fundDetail",
       "/memberSecurities":"https://apigwdev.mkk.com.tr/api/vyk/memberSecurities",
       "/blockedDisclosures":"https://apigwdev.mkk.com.tr/api/vyk/blockedDisclosures",
       "/caEventStatus":"https://apigwdev.mkk.com.tr/api/vyk/caEventStatus",
       }

class ApiServices:
    def __init__(self) -> None:
        load_dotenv()
        self.api_key = os.getenv("API_KEY")
        self.secret_api_key = os.getenv("API_SECRET")

        if self.api_key is None or self.secret_api_key is None:
            raise ValueError("Does not found: API_KEY or API_SECRET")

        self.session = requests.Session()
        self.session.auth = HTTPBasicAuth(self.api_key, self.secret_api_key)
        self.session.headers.update(
            {"Content-Type": "application/json", "Accept": "application/json"}
        )

    def get_members(self):
        r = requests.get(URL["/members"], auth=self.session.auth)
        r.raise_for_status()
        return r.json()

    def disclosures(self, disclosureIndex:int, disclosureClass:str, disclosureType:str, companyId:Optional[str] = None):
        params = {
                  "disclosureIndex":disclosureIndex,
                  "disclosureClass":disclosureClass,
                  "disclosureType":disclosureType,
                  }
        if companyId is not None:
            params["companyId"] = companyId
        
        r = requests.get(URL["/disclosures"], auth=self.session.auth, params=params)
        r.raise_for_status()
        return r.json()

    def disclosure_detail(self,disclosureIndex:int, fileType:str = "data", subReportList:Optional[str]=None):
        endpoint:str = f"{URL["/disclosureDetail"]}/{disclosureIndex}"

        params = {
                  "fileType":fileType
                  }

        if subReportList is not None:
            params["subReportList"] = subReportList

        r = requests.get(endpoint, auth=self.session.auth, params=params)
        r.raise_for_status()
        return r.json()

    def download_attachment(self, attachmentUrl:str, file_name:str):
        corrected_url = attachmentUrl.replace("https://vykapialpha.mkk.com.tr/api/vyk/downloadAttachment","https://apigwdev.mkk.com.tr/api/vyk/downloadAttachment")
        target_dir = Path("data")
        target_dir.mkdir(parents=True, exist_ok=True)
        file_path = target_dir / file_name
        r = requests.get(corrected_url, auth=self.session.auth, stream=True, timeout=15)
        print(r.text)
        r.raise_for_status()
        with open(file_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        return str(file_path)

    def last_disclosure(self):
        r = requests.get(URL["/lastDisclosureIndex"], auth=self.session.auth)
        print(r.text)
        print(r.status_code)
        r.raise_for_status()
        return r.json()

class ExportData:
    def __init__(self, data, filename:str, export_type:str) -> None:
        self.data = data
        self.filename = filename
        self.export_type = export_type.lower()

    def export(self) -> None:
        match self.export_type:
            case "json":
                self.as_json()
            case _:
                print("Invalid export type!")

    def as_json(self):
        try:
            filename_json:str = self.filename + ".json"
            with open(filename_json, "w", encoding="utf-8") as f:
                json.dump(self.data, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(e)

#Examples

#members = ApiServices().get_members()
#disclosure_detail = ApiServices().disclosure_detail(1231017)
#disclosures = ApiServices().disclosures(1221017,"DG","DG")
#download_attachment = ApiServices().download_attachment("https://vykapialpha.mkk.com.tr/api/vyk/downloadAttachment/4028328c8588f3010185df21f58c6665", "MİA Teknoloji BDR 31.12.2022.pdf")
#last_disclosure = ApiServices().last_disclosure()
#ExportData(last_disclosure, "son_bildirim", "json").export()
