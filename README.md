# PID stop

Just a quick pid stop. Hitting the gym, relearning basic controls.

https://github.com/user-attachments/assets/4fad2a56-8026-44c4-8270-50be87810d47

## References 📚

https://statusfailed.com/blog/2022-12-08-pid-controller-in-the-openai-gym/

From my understanding ...

- since Gymnasium's CartPole-v1 has each step of 0.02 seconds, the kd is set at 100 to compensate
for smaller derivative error
- since we're summing the angle and position control outputs, the ratio between proportion terms matter.
    - A 1:1 angle to position ratio means that cart control output would dominate simply due to differing scales between meters and radians
    - A 5:1 angle to position ratio balances the scaling; a larger ratio like 50:1 would disregard cart position
