class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        car_fleets = 0
        prev_hrs = 0
        for p, s in cars:
            hrs = (target-p)/s
            if hrs > prev_hrs:
                car_fleets += 1
                prev_hrs = hrs        
        return car_fleets
