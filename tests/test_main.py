import pytest
from selenium import webdriver
from pages.anasayfa import Anasayfa
from pages.login import TestBasariliGiris


class TestKayitOl:
    def test_basarili_giris(self,driver):
        anasayfa = Anasayfa(driver)

        anasayfa.basarili_kayit_denemesi()

    def test_login_denemesi_success(self, driver):
        login = TestBasariliGiris(driver)

        login.test_basarili_giris_denemesi()



