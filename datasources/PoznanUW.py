from __future__ import annotations

import os
from dataclasses import dataclass
from dotenv import load_dotenv, dotenv_values
import urllib.request


class PoznanUWDataSource:
	def __init__(self) -> None:
		self.url = "https://www.poznan.uw.gov.pl/oferty-pracy.xml"
		load_dotenv()
	
	def fetch_offers(self):
		request = urllib.request.Request(
			self.url,
			headers={"User-Agent": f"{os.getenv("app_name")}/{os.getenv("version")} ({os.getenv("system_info")}; +{os.getenv("contact")})"}
		)

		with urllib.request.urlopen(request, timeout=20) as response:
			print(response)
		#return JobOffer()