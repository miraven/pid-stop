# PID stop

Just a quick pid stop. Hitting the gym, relearning basic controls.

https://github.com/user-attachments/assets/4445d37c-afb7-4425-9639-eec1050b7f0f


<details><summary>Just angle PD controller</summary>

https://github.com/user-attachments/assets/72614035-a55d-4444-b08a-5182ecc7e10c

</details>

## References 📚

https://statusfailed.com/blog/2022-12-08-pid-controller-in-the-openai-gym/

From my understanding ...

- since Gymnasium's CartPole-v1 has each step of 0.02 seconds, the kd is set at 100 to compensate
for smaller derivative error
- since we're summing the angle and position control outputs, the ratio between proportion terms matter.
    - A 1:1 angle to position ratio means that cart control output would dominate simply due to differing scales between meters and radians
    - A 5:1 angle to position ratio balances the scaling; a larger ratio like 50:1 would disregard cart position
