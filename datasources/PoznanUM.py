#Urząd Miasta i Miejskie Jednostki Organizacyjne mają taką samą strukturę endpointu.
#Czy powinienem je scalić i przekazać tylko inny adres? Może
#Czy to przerost formy nad treścią i lepiej po prostu skopiować kod i zmienić parę nazw? Chyba tak

from __future__ import annotations

import os
import re
import datetime as dt
from dotenv import load_dotenv, dotenv_values
import json
import urllib.request
from joboffer import JobOffer

class PoznanUMDataSource:
	def __init__(self):
		self.url = "https://bip.poznan.pl/api-json/bip/oferty-pracy/urzad-miasta-poznania/"
		load_dotenv()
		assert self.fetch_offers is not None
	
	def fetch_offers(self) -> set:
		request = urllib.request.Request(
			self.url,
			headers={"User-Agent": f'{os.getenv("app_name")}/{os.getenv("version")} ({os.getenv("system_info")} ; +{os.getenv("contact")})'}
		)

		with urllib.request.urlopen(request, timeout=20) as response:
			payload = json.load(response)
		
		offers_list = payload.get("bip.poznan.pl", {}).get("data", [])
		result = set()

		for offer in offers_list:
			items = offer.get("oferty_pracy", {}).get("items", [])
			for item in items:
				for raw_offer in item.get("oferta", []):
					#Sprawdź datę
					deadline_str = raw_offer.get("termin_skladania_ofert", "")
					deadline_date = None
					if deadline_str:
						try:
							deadline_date = dt.date.fromisoformat(deadline_str)
						except Exception:
							try:
								deadline_date = dt.datetime.fromisoformat(deadline_str).date()
							except Exception:
								deadline_date = None

					if deadline_date is not None and deadline_date < dt.date.today():
						continue

					# Sprawdź tytuł
					title = raw_offer.get("stanowisko", "") or ""
					keywords_re = re.compile(r"\b(it|system|administrator|developer|helpdesk|wsparcie|telekom|informatyk)\b", re.IGNORECASE)
					if not keywords_re.search(title):
						continue

					result.add(
						JobOffer(
							source = "bip.poznan.pl:miejskie-jednostki-organizacyjne",
							offer_id = str(raw_offer.get("id", "")),
							title = raw_offer.get("stanowisko", ""),
							organization = raw_offer.get("nazwa_organizacja", ""),
							published_at = dt.date.fromisoformat(raw_offer.get("data_publikacji", "")),
							deadline_at = dt.date.fromisoformat(raw_offer.get("termin_skladania_ofert", "")),
							url = raw_offer.get("link", ""),
						)
					)
		return result