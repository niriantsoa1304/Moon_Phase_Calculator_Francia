from datetime import datetime, date
from astropy.time import Time
from astropy.coordinates import EarthLocation, get_sun, get_body
import astropy.units as u
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

class MoonPhaseCalculator:
    """Calculate moon phase and illumination for any date"""
    
    def __init__(self, location=None):
        """Initialize with an optional observing location"""
        if location is None:
            # Default location (Greenwich Observatory)
            self.location = EarthLocation(lat=51.4769*u.deg, lon=0.0005*u.deg, height=0*u.m)
        else:
            self.location = location
    
    def calculate_phase_angle(self, observation_time):
        """
        Calculate the phase angle (Sun-Earth-Moon angle)
        Returns angle in degrees (0 = full moon, 180 = new moon)
        """
        # Get positions of Sun and Moon at given time
        sun_pos = get_sun(observation_time)
        moon_pos = get_body('moon', observation_time)
        
        # Calculate elongation (angular separation between Sun and Moon)
        elongation = sun_pos.separation(moon_pos)
        
        # Phase angle = 180 - elongation
        phase_angle = elongation 
        
        return phase_angle.to(u.deg).value
    
    def calculate_illumination(self, phase_angle):
        """
        Calculate percentage of moon's illuminated surface visible from Earth
        Formula: Illumination = (1 + cos(phase_angle)) / 2 * 100
        """
        phase_rad = np.radians(phase_angle)
        illumination = (1 - np.cos(phase_rad)) / 2 * 100        
        return illumination
    
    def get_phase_name(self, moon_age):
        if moon_age < 1:
            return "New Moon"
        elif moon_age < 7.4:
            return "Waxing Crescent"
        elif moon_age < 8.4:
            return "First Quarter"
        elif moon_age < 14.8:
            return "Waxing Gibbous"
        elif moon_age < 15.8:
            return "Full Moon"
        elif moon_age < 22.1:
            return "Waning Gibbous"
        elif moon_age < 23.1:
            return "Last Quarter"
        elif moon_age < 29:
            return "Waning Crescent"
        else:
            return "New Moon"
    
    def get_moon_age(self, observation_time):
        """
        Calculate moon age (days since last new moon)
        """
        phase_angle = self.calculate_phase_angle(observation_time)
        
        synodic_month = 29.53058867  # days
        
        # Normalize phase angle: 0° (full) to 360° (new)
        normalized_angle = phase_angle        
        moon_age = (phase_angle / 360) * synodic_month
        
        return moon_age
    
    def get_moon_phase(self, target_date):
        """
        Get complete moon phase information for a given date
        """
        # FIX: Convert date to string format that Time() understands
        # Format as YYYY-MM-DD string
        date_string = target_date.strftime('%Y-%m-%d')
        observation_time = Time(date_string)  # Now this works!
        
        # Calculate all metrics
        phase_angle = self.calculate_phase_angle(observation_time)
        illumination = self.calculate_illumination(phase_angle)
        moon_age = self.get_moon_age(observation_time)
        phase_name = self.get_phase_name(moon_age)
        
        return {
            'date': target_date,
            'phase_name': phase_name,
            'illumination_percent': illumination,
            'phase_angle_degrees': phase_angle,
            'moon_age_days': moon_age
        }
    
    def display_phase(self, phase_info):
        
        print("\n" + "="*50)
        print(f"MOON PHASE CALCULATOR")
        print("="*50)
        print(f"Date: {phase_info['date']}")
        print(f"Phase: {phase_info['phase_name']}")
        print(f"Illumination: {phase_info['illumination_percent']:.1f}%")
        print(f"Phase angle: {phase_info['phase_angle_degrees']:.1f}°")
        print(f"Moon age: {phase_info['moon_age_days']:.1f} days")
        
        # Add visual representation
        self.img_moon_phase(phase_info['phase_name'])
        
    def img_moon_phase(self, phase):
        img_phase = {
            "New Moon" : "new_moon.png",
            "Waxing Crescent" : "waxing_crescent.png",
            "First Quarter" : "first_quarter.png",
            "Waxing Gibbous" : "waxing_gibbous.png",
            "Full Moon" : "full_moon.png",
            "Waning Gibbous" : "waning_gibbous.png",
            "Last Quarter" : "third_quarter.png",
            "Waning Crescent" : "waning_crescent.png",
            "New Moon" : "new_moon.png"
        }
        
        url_image = "img_moon/" + img_phase[phase]
        
        try:
            img = Image.open(url_image)
            plt.imshow(img)
            plt.axis('off') 
            plt.title(phase)
            plt.show()
        except FileNotFoundError:
            print("Image non trouvée")
            
def main():
    print("\nWelcome to the Moon Phase Calculator !")
    print("-" * 40)
    
    # Initialize calculator
    calculator = MoonPhaseCalculator()
    
    while True:
        print("\nOptions:")
        print("1. Get today's moon phase")
        print("2. Get moon phase for specific date")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            # Today's phase
            today = datetime.now().date()
            phase_info = calculator.get_moon_phase(today)
            calculator.display_phase(phase_info)
            
        elif choice == '2':
            # Specific date
            date_str = input("Enter date (YYYY-MM-DD): ").strip()
            try:
                target_date = date.fromisoformat(date_str)
                phase_info = calculator.get_moon_phase(target_date)
                calculator.display_phase(phase_info)
            except ValueError:
                print("Invalid date format. Please use YYYY-MM-DD")      
        elif choice == '3':
            print("\nThank you for using the Moon Phase Calculator!")
            break
        else:
            print("Invalid choice. Please enter 1-3")


if __name__ == "__main__":
    main()