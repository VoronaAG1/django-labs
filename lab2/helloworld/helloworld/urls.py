# -*- coding: utf-8 -*-
from django.conf.urls.defaults import patterns, include, url
from django.contrib import admin
admin.autodiscover()

urlpatterns = patterns('',
    url(r'^$', 'flatpages.views.home', name='home'),
    url(r'^hello/$', 'flatpages.views.home', name='hello'),
    url(r'^admin/', include(admin.site.urls)),
)