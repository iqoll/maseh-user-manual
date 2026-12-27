{#- Sampul PDF panduan. Dirender oleh plugin print-site; gayanya ada di pdf/pdf.css.
    Path gambar relatif terhadap halaman cetak (cetak-panduan/). -#}
{%- set pdf = config.extra.pdf -%}
<div class="cover">
  <img class="cover__logo" src="../assets/images/maseh-logo.png" alt="MASEH">

  <div class="cover__text">
    <p class="cover__title">{{ pdf.title }}</p>
    {% if pdf.subtitle %}<p class="cover__lead">{{ pdf.subtitle }}</p>{% endif %}

    <dl class="cover__meta">
      {% if pdf.version %}<div><dt>Versi aplikasi</dt><dd>{{ pdf.version }}</dd></div>{% endif %}
      <div><dt>Diperbarui</dt><dd>{{ pdf.date }}</dd></div>
      {% if config.site_author %}<div><dt>Disusun oleh</dt><dd>{{ config.site_author }}</dd></div>{% endif %}
    </dl>
  </div>

  <div class="cover__visual">
    <img src="../assets/screenshots/home.png" alt="">
    <img src="../assets/screenshots/meals.png" alt="">
    <img src="../assets/screenshots/chat.png" alt="">
  </div>

  {% if config.copyright %}<p class="cover__foot">{{ config.copyright }}</p>{% endif %}
</div>
