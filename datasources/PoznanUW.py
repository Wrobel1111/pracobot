from __future__ import annotations

import os
import re
import datetime as dt
from dotenv import load_dotenv, dotenv_values
import urllib.request
import xml.etree.ElementTree as ET
from joboffer import JobOffer
from email.utils import parsedate_to_datetime


class PoznanUWDataSource:
	def __init__(self) -> None:
		self.url = "https://www.poznan.uw.gov.pl/oferty-pracy.xml"	
		load_dotenv()
		assert self.fetch_offers is not None
	
	def fetch_offers(self) -> set:
		request = urllib.request.Request(
			self.url,
			headers={"User-Agent": f'{os.getenv("app_name")}/{os.getenv("version")} ({os.getenv("system_info")} ; +{os.getenv("contact")})'}
		)

		with urllib.request.urlopen(request, timeout=20) as response:
			payload = response.read().decode("utf-8", errors="ignore")

		root = ET.fromstring(payload)
		result = set()
		
		for item in root.findall("./channel/item"):
			#Sprawdź nazwę
			description = (item.findtext("description") or "").strip()
			keywords_re = re.compile(r"\b(it|system|administrator|developer|helpdesk|wsparcie|telekom|informatyk)\b", re.IGNORECASE)
			if not keywords_re.search(description):
				continue
		
			#Sparsuj datę opublikowania - biblioteka XMLowa wszędzie zwraca wartość lub None
			pubDate = None
			try:
				pubDate = parsedate_to_datetime(item.get("pubDate"))
			except:
				pass
			finally:
				if pubDate is not None:
					pubDate = pubDate.date()
				else:
					pubDate = dt.date.today()

			result.add(
				JobOffer(
					source = "poznan.uw.gov.pl:oferty-pracy",
					offer_id = (item.findtext("guid") or item.findtext("title") or "").strip(),
					title = description,
					organization = "N/D",
					published_at = pubDate,
					deadline_at = dt.date.today(),
					url = "https://www.poznan.uw.gov.pl/" + (item.findtext("guid") or ""),
				)
			)
		return result