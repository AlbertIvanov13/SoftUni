from unittest import TestCase, main
from project.gallery import Gallery

class GalleryTest(TestCase):
    def setUp(self):
        self.gallery = Gallery("SofiaGallery", "Sofia", 50.5)

    def test_init(self):
        self.assertEqual("SofiaGallery", self.gallery.gallery_name)
        self.assertEqual("Sofia", self.gallery.city)
        self.assertEqual(50.5, self.gallery.area_sq_m)
        self.assertEqual(True, self.gallery.open_to_public)
        self.assertEqual({}, self.gallery.exhibitions)

    def test_gallery_name_validation(self):
        with self.assertRaises(ValueError) as e:
            self.gallery.gallery_name = "Sofia Gallery"
        self.assertEqual("Gallery name can contain letters and digits only!", str(e.exception))

    def test_city_validation(self):
        with self.assertRaises(ValueError) as e:
            self.gallery.city = ""
        self.assertEqual("City name must start with a letter!", str(e.exception))

        with self.assertRaises(ValueError) as e:
            self.gallery.city = "1Sofia"
        self.assertEqual("City name must start with a letter!", str(e.exception))

    def test_area_sq_m_validation(self):
        with self.assertRaises(ValueError) as e:
            self.gallery.area_sq_m = -10
        self.assertEqual("Gallery area must be a positive number!", str(e.exception))

        with self.assertRaises(ValueError) as e:
            self.gallery.area_sq_m = 0.0
        self.assertEqual("Gallery area must be a positive number!", str(e.exception))

    def test_add_exhibition(self):
        exhibition_name = "NewExhibition"
        year = 2025
        result = self.gallery.add_exhibition(exhibition_name, year)
        self.assertEqual(f'Exhibition "{exhibition_name}" added for the year {year}.', result)

        year = 2026
        result = self.gallery.add_exhibition(exhibition_name, year)
        self.assertEqual(f'Exhibition "{exhibition_name}" already exists.', result)

    def test_remove_exhibition(self):
        exhibition_name = "NewExhibition"
        year = 2025
        self.gallery.add_exhibition(exhibition_name, year)

        result = self.gallery.remove_exhibition(exhibition_name)
        self.assertEqual(f'Exhibition "{exhibition_name}" removed.', result)

        result = self.gallery.remove_exhibition(exhibition_name)
        self.assertEqual(f'Exhibition "{exhibition_name}" not found.', result)

    def test_list_exhibitions(self):
        exhibition_name = "NewExhibition"
        first_year = 2025
        self.gallery.add_exhibition(exhibition_name, first_year)
        exhibition_name2 = "NewExhibition2"
        second_year = 2026
        self.gallery.add_exhibition(exhibition_name2, second_year)
        exhibition_name3 = "NewExhibition3"
        third_year = 2027
        self.gallery.add_exhibition(exhibition_name3, third_year)

        result = self.gallery.list_exhibitions()
        self.assertEqual('\n'.join(["NewExhibition: 2025", "NewExhibition2: 2026", "NewExhibition3: 2027"]), result)

        self.gallery.open_to_public = False
        result = self.gallery.list_exhibitions()
        self.assertEqual(f'Gallery {self.gallery.gallery_name} is currently closed for public! Check for updates later on.', result)

if __name__ == '__main__':
    main()