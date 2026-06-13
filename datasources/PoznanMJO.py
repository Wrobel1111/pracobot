from __future__ import annotations

import os
import re
from dataclasses import dataclass
from dotenv import load_dotenv, dotenv_values
import json
import urllib.request
from main import JobOffer

class PoznanMJODataSource:
	def __init__(self):
		self.url = "https://bip.poznan.pl/api-json/bip/oferty-pracy/miejskie-jednostki-organizacyjne/"
		load_dotenv()
	
	def fetch_offers(self):
		request = urllib.request.Request(
			self.url,
			headers={"User-Agent": f"{os.getenv("app_name")}/{os.getenv("version")} ({os.getenv("system_info")}; +{os.getenv("contact")})"}
		)

		with urllib.request.urlopen(request, timeout=20) as response:
			payload = json.load(response)
		
		offers_list = payload.get("bip.poznan.pl", {}).get("data", [])
		result = []

		for offer in offers_list:
			items = offer.get("oferty_pracy", {}).get("items", [])
			for item in items:
				for raw_offer in item.get("oferta", []):
					filter = re.compile('')
					match = 
					if 

					result.append(
						JobOffer(
							source="bip.poznan.pl:miejskie-jednostki-organizacyjne",
							offer_id=str(raw_offer.get("id", "")),
							title=raw_offer.get("stanowisko", ""),
							organization=raw_offer.get("nazwa_organizacja", ""),
							published_at=raw_offer.get("data_publikacji", ""),
							deadline_at=raw_offer.get("termin_skladania_ofert", ""),
							url=raw_offer.get("link", ""),
						)
					)
		return result

	# 	return self._map_to_job_offers(payload)

	# def _map_to_job_offers(self, payload: dict) -> list[JobOffer]:
	# 	offers: list[JobOffer] = []

	# 	# Struktura tego endpointu jest gleboka, wiec czytamy ja krok po kroku.
	# 	data_list = payload.get("bip.poznan.pl", {}).get("data", [])

	# 	for data_entry in data_list:
	# 		items = data_entry.get("oferty_pracy", {}).get("items", [])
	# 		for item in items:
	# 			for raw_offer in item.get("oferta", []):
	# 				offers.append(
	# 					JobOffer(
	# 						source="bip.poznan.pl:miejskie-jednostki-organizacyjne",
	# 						offer_id=str(raw_offer.get("id", "")),
	# 						title=raw_offer.get("stanowisko", ""),
	# 						organization=raw_offer.get("nazwa_organizacja", ""),
	# 						published_at=raw_offer.get("data_publikacji", ""),
	# 						deadline_at=raw_offer.get("termin_skladania_ofert", ""),
	# 						url=raw_offer.get("link", ""),
	# 					)
	# 				)

	# 	return offers