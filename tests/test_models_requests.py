import pytest

from unittest import TestCase
from pydantic import ValidationError

from app.models import requests


class TestMaterialIsotope(TestCase):
    def test_isotope_valid(self):
        isotope = requests.MaterialIsotope(
            symbol="C", mass_number="12", mass_fraction="0.9"
        )

        assert isotope.symbol == "C"
        assert isotope.mass_number == 12
        assert isotope.mass_fraction == 0.9


class TestMaterial(TestCase):
    def test_material_with_name_valid(self):
        material = requests.Material(name="Acrylic")

        assert material.name == "Acrylic"
        assert material.isotopes == None

    def test_material_with_isotopes_valid(self):
        isotopes = [
            requests.MaterialIsotope(symbol="C", mass_number="12", mass_fraction="0.9")
        ]
        material = requests.Material(isotopes=isotopes)

        assert material.name == None
        assert material.isotopes == isotopes

    def test_material_with_name_and_isotopes_invalid(self):
        isotopes = [
            requests.MaterialIsotope(symbol="C", mass_number="12", mass_fraction="0.9")
        ]

        with self.assertRaisesRegex(ValidationError, r"Expected either"):
            requests.Material(name="Acrylic", isotopes=isotopes)

    def test_empty_material_invalid(self):
        with self.assertRaisesRegex(ValidationError, r"Expected one of"):
            requests.Material()


class TestAlphaList(TestCase):
    def test_alphalist_with_element_valid(self):
        alpha_list = requests.AlphaList(element="Bi212")

        assert alpha_list.element == "Bi212"
        assert alpha_list.alphas == None

    def test_alphalist_with_alphas_valid(self):
        alphas = {1.0: 1.11e-30}
        alpha_list = requests.AlphaList(alphas=alphas)

        assert alpha_list.element == None
        assert alpha_list.alphas == alphas

    def test_alphalist_with_element_and_alphas_invalid(self):
        alphas = {1.0: 1.11e-30}

        with self.assertRaisesRegex(ValidationError, r"Expected either"):
            requests.AlphaList(element="Bi212", alphas=alphas)

    def test_empty_alphalist_invalid(self):
        with self.assertRaisesRegex(ValidationError, r"Expected one of"):
            requests.AlphaList()


class TestAlphaListRequest(TestCase):
    def test_alphalist_request_valid(self):
        alpha_list = requests.AlphaList(element="Bi212")
        isotopes = [
            requests.MaterialIsotope(symbol="C", mass_number="12", mass_fraction="0.9")
        ]
        material = requests.Material(isotopes=isotopes)

        alpha_list_request = requests.AlphaListRequest(
            material=material, alpha_list=alpha_list
        )

        assert alpha_list_request.material == material
        assert alpha_list_request.alpha_list == alpha_list

    def test_alphalist_request_valid_with_options(self):
        alpha_list = requests.AlphaList(element="Bi212")
        isotopes = [
            requests.MaterialIsotope(symbol="C", mass_number="12", mass_fraction="0.9")
        ]
        material = requests.Material(isotopes=isotopes)
        options = requests.Options(data_source="jendl")

        alpha_list_request = requests.AlphaListRequest(
            material=material, alpha_list=alpha_list, options=options
        )

        assert alpha_list_request.material == material
        assert alpha_list_request.alpha_list == alpha_list
        assert alpha_list_request.options == options

    def test_alphalist_request_invalid(self):
        with self.assertRaisesRegex(ValidationError, r"Expected one of"):
            alpha_list = requests.AlphaList(element="Bi212")
            requests.AlphaListRequest(
                alpha_list=alpha_list, material=requests.Material()
            )


class TestChainList(TestCase):
    def test_chainlist_with_element_valid(self):
        chain_list = requests.ChainList(element="Th232")

        assert chain_list.element == "Th232"
        assert chain_list.chain == None

    def test_chainlist_with_chain_valid(self):
        chain = {"Th232": 1.11e-30}
        chain_list = requests.ChainList(chain=chain)

        assert chain_list.element == None
        assert chain_list.chain == chain

    def test_chainlist_with_element_and_chain_invalid(self):
        chain = {"Th232": 1.11e-30}

        with self.assertRaisesRegex(ValidationError, r"Expected either"):
            requests.ChainList(element="Th232", chain=chain)

    def test_empty_chainlist_invalid(self):
        with self.assertRaisesRegex(ValidationError, r"Expected one of"):
            requests.ChainList()


class TestChainListRequest(TestCase):
    def test_chainlist_request_valid(self):
        chain_list = requests.ChainList(element="Th232")
        isotopes = [
            requests.MaterialIsotope(symbol="C", mass_number="12", mass_fraction="0.9")
        ]
        material = requests.Material(isotopes=isotopes)

        chain_list_request = requests.ChainListRequest(
            material=material, chain_list=chain_list
        )

        assert chain_list_request.material == material
        assert chain_list_request.chain_list == chain_list

    def test_chainlist_request_valid_with_options(self):
        chain_list = requests.ChainList(element="Th232")
        isotopes = [
            requests.MaterialIsotope(symbol="C", mass_number="12", mass_fraction="0.9")
        ]
        material = requests.Material(isotopes=isotopes)
        options = requests.Options(data_source="jendl")

        chain_list_request = requests.ChainListRequest(
            material=material, chain_list=chain_list, options=options
        )

        assert chain_list_request.material == material
        assert chain_list_request.chain_list == chain_list
        assert chain_list_request.options == options

    def test_chainlist_request_invalid(self):
        with self.assertRaisesRegex(ValidationError, r"Expected one of"):
            chain_list = requests.ChainList(element="Bi212")
            requests.ChainListRequest(
                chain_list=chain_list, material=requests.Material()
            )


class TestOptions(TestCase):
    def test_options_valid(self):
        options = requests.Options(data_source="jendl")

        assert options.data_source == "jendl"

    def test_empty_options_valid_default_to_talys(self):
        options = requests.Options()

        assert options.data_source == "talys"

    def test_options_invalid(self):
        with self.assertRaises(ValidationError):
            requests.Options(data_source="invalid")
        pass
