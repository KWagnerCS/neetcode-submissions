class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # we have position (miles) and speed (mph) info for each car
        # we have a set target
        # cars can't pass, once they reach the same position (at or before the target destination), they join the same car fleet
        # we need to find the number of different car fleets

        # we can think of the # of hrs to reach the target. 
        # cars are bounded by the slowest car ahead of them
        
        # hrs to target = target / speed
        # reaches car ahead IF hrs to target * speed >= distance (position1 - position2)
        # 
        # ex. [8, 0]  [0.5, 6]

        # 8.5, 6
        # 9, catches up

        # 8+0.5x = 6x
        # 8 = 5.5x
        # meets at 8/5.5 hrs

        # cars meet at (initial distance) / (speed difference) = t
        # cars meet if t < ahead Car's hrs to target

        # so, scan from the furthest ahead car to last, comparing each one
        # car_fleet initially = n
        # each time a car meets, car_fleet -= 1

        # lets try sorting for now


        cars = sorted(zip(position, speed), reverse=True)
        car_fleets = len(position)
        car_ahead = cars[0] # unique positions so don't have to worry about overlapping cars
        for p, s in cars:
            hrs = (target-car_ahead[0])/car_ahead[1] # 2.5
            gap = car_ahead[0] - p # 2
            speed_diff = s - car_ahead[1] # -1
            temp = car_ahead
            car_ahead = (p,s)
            if speed_diff > 0:
                t = gap / speed_diff # 1
                if t <= hrs:
                    car_fleets -= 1 #2 
                    car_ahead = temp
            
        
            
        
        # [4,2,0] [1,3,2]
        # [0,4,2] [2,1,3]


        # current progress: this doesnt work because it needs to consider t
        return car_fleets














