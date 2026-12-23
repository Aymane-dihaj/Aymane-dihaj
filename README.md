<picture>
  <source media="(prefers-color-scheme: dark)" srcset="header-dark.svg">
  <img src="header-light.svg" width="100%" alt="The name NOZEL drawn as a maze. A learning agent needs 54,478 steps to cross it the first time and 84 after 2,000 tries.">
</picture>

# Hey, I'm Nozel

I'm an RL engineer at [Rise Data Labs](https://risedatalabs.com/), and a full-stack engineer who came up through C and C++ at 1337. I don't get attached to frameworks or trends. I get attached to outcomes.

**[See my work on nozel.me](https://nozel.me)** or ask the AI assistant there anything about me. You can also find me on [LinkedIn](https://www.linkedin.com/in/aymane-dihaj-66692b29b/) or [send me an email](mailto:dev.nozel@gmail.com).

<details>
<summary><b>The animation above is a real training run. How does it work?</b></summary>
<br>

The letters of my name are walls. A small agent starts on the left and is rewarded only when it reaches the square on the right. Nobody tells it where that is.

On its first try it stumbles around for **54,478 steps**. Each time it gets out, it remembers a little more about which cells lead there, and that memory is the orange spreading back from the exit. After 2,000 tries it walks out in **84 steps**, which a separate search confirms is the shortest route possible.

It's tabular Q-learning in one Python file with no dependencies. Run it yourself, or change the letters and watch it learn a different name:

```sh
git clone https://github.com/Aymane-dihaj/Aymane-dihaj && cd Aymane-dihaj
python3 train.py
```

[Read train.py](train.py)

</details>

## Things I've built

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://nozel.me/projects/sentienteos"><img src="images/sentienteos.jpg" alt="Sentienteos home page"></a>
      <br><b><a href="https://nozel.me/projects/sentienteos">Sentienteos</a></b>
      <br>Website for a geospatial intelligence company, with scroll-driven animation. Next.js, Framer Motion, MDX.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Aymane-dihaj/ServX"><img src="images/servx.jpg" alt="ServX logo"></a>
      <br><b><a href="https://github.com/Aymane-dihaj/ServX">ServX</a></b>
      <br>An HTTP server written from scratch in C++, inspired by NGINX, with CGI support.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://nozel.me/projects/epong"><img src="images/epong.jpg" alt="ePong player dashboard"></a>
      <br><b><a href="https://nozel.me/projects/epong">ePong</a></b>
      <br>Real-time multiplayer Pong with matchmaking and tournaments. JavaScript, Django, Three.js.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Aymane-dihaj/CoinX"><img src="images/coinx.jpg" alt="CoinX on a laptop and a phone"></a>
      <br><b><a href="https://github.com/Aymane-dihaj/CoinX">CoinX</a></b>
      <br>Crypto tracker with live prices, charts and coin comparisons. React, TypeScript.
    </td>
  </tr>
</table>

I've also built oil-spill detection and biodiversity dashboards on live satellite data. [The rest is on my site](https://nozel.me/projects).

## What I work with

**Languages:** TypeScript, JavaScript, Python, C, C++, Bash<br>
**Frontend:** React, Next.js, Tailwind CSS, Redux, TanStack Query, Mapbox<br>
**Backend:** Node.js, PostgreSQL, Supabase, Strapi<br>
**AI:** Anthropic API, Gemini API, Claude Code<br>
**Tooling:** Docker, GitHub Actions, Git, Linux<br>
**Learning:** React Native, Expo
