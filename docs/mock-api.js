/* hnvc mock-api — 정적 호스팅에서 죽은 백엔드를 대신한다.
   아카이브에 남은 응답만 담고 있으며, 없는 엔드포인트는 빈 값을 돌려준다. */
(function () {
  var CONFIG = {"API_URL": "", "UPLOAD_URL": "", "ALLOW_LOGGING": "false", "GA_TRACKING_ID": "", "DEV": "false", "YOUTUBE_EMBED_URL": "https://www.youtube.com/watch?v=-2wPEKxgVmk", "YOUTUBE_PLAYLIST": [{"youtubeStreamUrl": "https://www.youtube.com/watch?v=yovROyGdCao&list=PLWoZq_Pf0oIxHFpQn-mYjS8oL8bI7Brvn&ab_channel=HyundaiNVirtualCup", "youtubeThumbnailUrl": "https://i.ytimg.com/vi/yovROyGdCao/maxresdefault.jpg?v=673cc3d8", "description": " Hyundai N Virtual Cup | USA Regional Qualification Day 1"}, {"youtubeStreamUrl": "https://www.youtube.com/watch?v=-8tNIA2qkxI&list=PLWoZq_Pf0oIxHFpQn-mYjS8oL8bI7Brvn&index=2&ab_channel=HyundaiNVirtualCup", "youtubeThumbnailUrl": "https://i.ytimg.com/vi/-8tNIA2qkxI/maxresdefault.jpg?v=673cc205", "description": " Hyundai N Virtual Cup | EU Regional Qualification Day 1"}, {"youtubeStreamUrl": "https://www.youtube.com/watch?v=SNsD_ZAIM1o", "youtubeThumbnailUrl": "https://i.ytimg.com/vi/SNsD_ZAIM1o/maxresdefault.jpg?v=67455fae", "description": " Hyundai N Virtual Cup | China Regional Qualification Day 1"}, {"youtubeStreamUrl": "https://www.youtube.com/watch?v=g9TKoT4MI2Y", "youtubeThumbnailUrl": "https://i.ytimg.com/vi/g9TKoT4MI2Y/maxresdefault.jpg?v=67455e6c", "description": " Hyundai N Virtual Cup | Korea Regional Qualification Day 1"}, {"youtubeStreamUrl": "https://www.youtube.com/watch?v=WIlPrOVNbhk&list=PLWoZq_Pf0oIxHFpQn-mYjS8oL8bI7Brvn&index=2", "youtubeThumbnailUrl": "https://i.ytimg.com/vi/WIlPrOVNbhk/maxresdefault.jpg?v=6740f4f8", "description": " Hyundai N Virtual Cup | EU Regional Qualification Day 2"}, {"youtubeStreamUrl": "https://www.youtube.com/watch?v=YPN10kL8jzQ&list=PLWoZq_Pf0oIxHFpQn-mYjS8oL8bI7Brvn&index=1", "youtubeThumbnailUrl": "https://i.ytimg.com/vi/YPN10kL8jzQ/maxresdefault.jpg?v=6740f64e", "description": " Hyundai N Virtual Cup | USA Regional Qualification Day 2"}, {"youtubeStreamUrl": "https://www.youtube.com/watch?v=cTM1gqdM_lQ", "youtubeThumbnailUrl": "https://i.ytimg.com/vi/cTM1gqdM_lQ/maxresdefault.jpg?v=67455fae", "description": " Hyundai N Virtual Cup | China Regional Qualification Day 2"}, {"youtubeStreamUrl": "https://www.youtube.com/watch?v=8rN8mRe1y_g", "youtubeThumbnailUrl": "https://i.ytimg.com/vi/8rN8mRe1y_g/maxresdefault.jpg?v=67455e6c", "description": " Hyundai N Virtual Cup | Korea Regional Qualification Day 2"}, {"youtubeStreamUrl": "https://www.youtube.com/watch?v=ezS6hJEVNQ4&list=PLWoZq_Pf0oIwncM0iDpATLOFSpHRvGWQ4&index=2", "youtubeThumbnailUrl": "https://i.ytimg.com/vi/ezS6hJEVNQ4/maxresdefault.jpg", "description": "Hyundai N Virtual Cup | Europe Regional Semi-final"}, {"youtubeStreamUrl": "https://www.youtube.com/watch?v=-TFtL2kkYNM", "youtubeThumbnailUrl": "https://i.ytimg.com/vi/-TFtL2kkYNM/maxresdefault_live.jpg", "description": "Hyundai N Virtual Cup | USA Regional Semi-final"}, {"youtubeStreamUrl": "https://www.youtube.com/watch?v=1zPiRg9I5Ys", "youtubeThumbnailUrl": "https://i.ytimg.com/vi/1zPiRg9I5Ys/maxresdefault_live.jpg", "description": "Hyundai N Virtual Cup | Korea Regional Semi-final"}, {"youtubeStreamUrl": "https://www.youtube.com/watch?v=vHesMhIZrGs", "youtubeThumbnailUrl": "https://i.ytimg.com/vi/vHesMhIZrGs/maxresdefault_live.jpg", "description": "Hyundai N Virtual Cup | China Regional Semi-final"}]};
  var HOME = {"banners": [{"id": 24, "title": "Hyundai Elantra N TC", "assetUrl": null, "assetType": null, "targetUrl": "/tournamentdetails/446", "displayTitle": "Hyundai Elantra N TC", "displayContent": "Newly developed for the Hyundai N Virtual Cup", "lang": null, "region": 4, "status": 1, "createdAt": "2024-10-11T09:32:52.678484Z"}, {"id": 20, "title": "Hyundai N Virtual Cup Regulations Out Now", "assetUrl": null, "assetType": null, "targetUrl": "/tournamentdetails/446", "displayTitle": "Hyundai N Virtual Cup Regulations Out Now", "displayContent": null, "lang": null, "region": 4, "status": 1, "createdAt": "2024-10-11T09:30:47.582533Z"}], "news": [{"id": 174, "title": "Reminder to Submit Your Best Lap Time! Pre-Qualification Closes Nov. 14th.", "teaser": "Reminder to Submit Your Best Lap Time!", "content": "<p>Hello Racers,</p><p><br></p><p>A friendly reminder to submit your lap time to qualify for the Hyundai N Virtual Cup!</p><p><br></p><p>After the leaderboard reset on Oct. 31st, all previous lap times were cleared,</p><p>so be sure to get your updated lap time in to secure your spot.</p><p><br></p><p>Time is ticking until Pre-Qualification closes on Nov. 14th at 4:00 PM GMT.</p><p>Log in, hit the track, and submit your best lap time before the deadline!</p><p><br></p><p>Let’s see who can set the fastest time!</p><p>Good luck, and race on!</p>", "author": null, "lang": null, "region": 4, "status": 2, "featuredImage": "https://assets.hyundai-n-virtualcup.com/images/news/174/HNVC_Socials_PreQ-Extension.jpg", "published": "2024-11-06T10:35:00Z", "created": "2024-07-10T13:42:13.734897Z", "modified": "2024-11-29T10:37:28.871212Z", "gameId": 1, "createdUserId": 2}, {"id": 182, "title": "One Week Left for Pre-Qualification!", "teaser": "One Week Left for Pre-Qualification!", "content": "<p>Hey Racers,</p><p><br></p><p>We’re down to the final week for pre-qualification in the Hyundai N Virtual Cup! If you haven’t submitted your lap time yet, now’s the time to push for your best.</p><p><br></p><p>Log in, get on track, and give it everything you’ve got. Only a few days left to secure your spot—don’t miss your chance!</p><p><br></p><p>Good luck out there!</p>", "author": null, "lang": null, "region": 4, "status": 2, "featuredImage": "https://assets.hyundai-n-virtualcup.com/images/news/182/final week of pre-qual_02.jpg", "published": "2024-11-08T10:45:00Z", "created": "2024-07-10T13:42:13.734897Z", "modified": "2024-11-29T10:46:56.122073Z", "gameId": 1, "createdUserId": 2}, {"id": 190, "title": "Only 3 Days Left to Pre-Qualify!", "teaser": "Only 3 Days Left to Pre-Qualify!", "content": "<p>Attention Racers!</p><p><br></p><p>There are just 3 days left to secure your place in the Hyundai N Virtual Cup through pre-qualification! Currently, The Stig from the Europe region is holding the top spot with an impressive lap time of 01:28.494. Think you can beat it?</p><p><br></p><p>This is your last chance to put in your best lap and prove your skills. Don’t miss out on the opportunity to compete—hit the track and aim for the top of the leaderboard!</p><p><br></p><p>Good luck, and let’s see who can take on The Stig’s time! 🏁</p>", "author": null, "lang": null, "region": 4, "status": 2, "featuredImage": "https://assets.hyundai-n-virtualcup.com/images/news/190/canyoubeatit.png", "published": "2024-11-12T10:40:00Z", "created": "2024-07-10T13:42:13.734897Z", "modified": "2024-11-29T10:44:20.564205Z", "gameId": 1, "createdUserId": 2}, {"id": 195, "title": "Pre-Qualification Complete!", "teaser": "Pre-Qualification Complete!", "content": "<p>Thank you to everyone who participated in the Pre-Qualification phase of the Hyundai N Virtual Cup!</p><p>With over 2,700 participants, it's been an incredible start to the competition.</p><p><br></p><p>For Top 40 Drivers:</p><p>If you've made it into the Top 40, please fill out your driver information using the Google Form links below for your region.</p><p>This step is essential to confirm your spot in the Regional Qualification phase.</p><p><br></p><p>Google Form Links:</p><p><br></p><p>Europe Region : https://forms.gle/FAgpQEVj7CoK5SxN9</p><p>USA Region : https://forms.gle/vU7VF1geHxFW2aEo6</p><p>Korea Region : https://forms.gle/EAFRYTJnChssyTic8</p><p>*If you’re from the China region, please follow directions from the admin in wechat.</p><p><br></p><p>Important Note for All Drivers Close to Top 40:</p><p>Even if you placed outside the Top 40, we encourage you to fill out the form, especially if you’re close in ranking.</p><p>Some drivers may be ineligible or may not complete their information on time.</p><p>After 3 days, we’ll select the next eligible drivers in line to fill any remaining spots in the Top 40.</p><p><br></p><p>By completing the form, you are confirming:</p><p><br></p><p>That you can participate in all online rounds.</p><p>That you are eligible and prepared to travel for the World Final.</p><p>Once we confirm the information you’ve submitted, we’ll assign you the role to access the driver chat, officially securing your place in the upcoming races.</p><p><br></p><p>For Minor Participants:</p><p>If you are under the age of majority, please make sure to complete and upload the Minor Consent Form with your submission.</p><p><br></p><p>Please submit your details as soon as possible so we can move forward with preparations for the Regional Qualification phase.</p><p>Livery templates and guidelines will be uploaded ASAP, so keep an eye out for those to start personalizing your car!</p><p>Thank you all again for a fantastic pre-qualification phase. 🙏🏼</p><p><br></p><p>To those advancing, best of luck, and we’ll see you on the track! 🚗💨</p>", "author": null, "lang": null, "region": 4, "status": 2, "featuredImage": "https://assets.hyundai-n-virtualcup.com/images/news/195/pre-qual complete.png", "published": "2024-11-15T10:40:00Z", "created": "2024-07-10T13:42:13.734897Z", "modified": "2024-11-29T10:44:04.199862Z", "gameId": 1, "createdUserId": 2}, {"id": 162, "title": "Meet the Hyundai Elantra N TC – The Powerhouse Behind the Hyundai N Virtual Cup", "teaser": "Meet the Hyundai Elantra N TC – The Powerhouse Behind the Hyundai N Virtual Cup", "content": "<p>In the Hyundai N Virtual Cup, competitors are racing in one of Hyundai's finest performance machines: the Hyundai Elantra N TC.</p><p><br></p><p>Built with a focus on power, precision, and high performance, this car is perfectly suited for the high-stakes, competitive world of sim racing.</p><p><br></p><p><strong>Key Specifications:</strong></p><p><br></p><p><img src=\"https://assets.hyundai-n-virtualcup.com/images/news/162/HNVC_Socials_Car2.jpg\"></p><p><br></p><ul><li>2.0L Turbocharged Engine: The Elantra N TC’s 2.0L turbocharged engine packs a serious punch, delivering the kind of power needed for thrilling acceleration and tight control on each lap.</li><li>350 Horsepower (HP): With 350 HP under the hood, this car offers the raw speed and power essential for intense racing moments and skillful overtakes.</li><li>450 Nm of Torque: Generating 450 Nm of torque, the Elantra N TC responds instantly to driver input, maintaining control through fast corners and helping racers master every inch of the track.</li><li>6-Speed Sequential Gearbox: The sequential transmission allows for fast, smooth shifts, giving drivers precise control that can make the difference in competitive racing.</li><li>Front-Wheel Drive (FWD): Designed as a front-wheel-drive car, the Elantra N TC provides stability and agility, making it accessible and powerful for sim racers of all skill levels.</li></ul><p><br></p><p><br></p><p><strong>Why the Hyundai Elantra N TC?</strong></p><p><br></p><p>The Hyundai Elantra N TC represents Hyundai N’s commitment to performance engineering.</p><p><br></p><p>Developed and refined through years of competitive motorsport experience, this car brings the excitement of real-world racing to the virtual track.</p><p><br></p><p>With its track-ready setup, sim racers can experience the full potential of Hyundai’s performance-driven technology.</p><p><br></p><p>In the Hyundai N Virtual Cup, this car challenges drivers to harness its power and responsiveness to achieve peak performance.</p><p><br></p><p>It’s more than just a car—it’s a statement of Hyundai N’s passion for motorsport and innovation.</p><p><br></p><p>Experience the thrill of racing with the Hyundai Elantra N TC, every race in the Hyundai N Virtual Cup is an opportunity to push limits, refine skills, and experience the rush of a race-tuned performance machine.</p><p><br></p><p>As drivers take to the track, they’ll feel the intensity and excitement that only a car like this can deliver.</p><p><br></p><p><img src=\"https://assets.hyundai-n-virtualcup.com/images/news/162/HNVC_Socials_Car3.jpg\"></p><p><br></p>", "author": null, "lang": null, "region": 4, "status": 2, "featuredImage": "https://assets.hyundai-n-virtualcup.com/images/news/162/HNVC_Socials_Car1.jpg", "published": "2024-11-04T10:35:00Z", "created": "2024-07-10T13:42:13.734897Z", "modified": "2024-11-29T10:38:06.930959Z", "gameId": 1, "createdUserId": 2}], "tournamentYoutubeInformation": [], "tournamentStreamingUrl": null};
  var TOURNAMENTS = {"inProgressTournament": null, "finishedTournament": {"id": 512, "organizerId": null, "region": 4, "tournamentFormat": 4, "gameModeId": null, "title": "World Finals", "numParticipants": 5, "playoffType": 0, "numPlayoffParticipants": 0, "isThirdPlaceExists": false, "groupStageType": 0, "numPerGroup": 0, "groupTieBreaker": 0, "isInviteOnly": false, "checkInDeadline": null, "isAutoAssignTeams": false, "isAutoAssignTime": false, "allowTimeDuplication": false, "isOfflineEvent": false, "primaryStreamUrl": null, "skillLevel": 0, "bannerUrl": "https://assets.hyundai-n-virtualcup.com/images/tournament/512/WF_Hyundai.jpg", "description": null, "prizes": "100", "prizesDesc": null, "rules": "<p><br></p>", "spectatorGuide": null, "startDate": "2025-01-10T23:00:00Z", "endDate": "2025-01-13T23:00:00Z", "status": 200, "signupFee": null, "signupFeeCurrency": null, "signupDate": "2024-12-31T23:00:00Z", "signupEndDate": "2025-01-04T23:00:00Z", "announcedDate": "2025-01-08T23:00:00Z", "organizerName": null, "myParticipation": null, "tournamentParticipant": [], "tournamentStage": [{"id": 791, "title": "Race", "stageType": 40, "matchSetFormat": 10, "index": 2, "status": 2, "nextStageId": 0, "maxParticipants": 5, "numParticipants": 0, "numParticipantsToProceed": 1, "trackId": 3, "carGroupId": 153, "timeOfDay": null, "weather": 3, "assists": {"id": 0, "title": null, "absAllowed": 1, "tcAllowed": 1, "stabilityAid": 0, "autoClutch": 0, "tyreBlankets": 1, "forceVirtualMirror": 1, "sortOrder": null}, "realism": {"id": 0, "title": null, "fuelRate": 100, "damageRate": 50, "tyreWearRate": 100, "allowedTiresOut": 2, "maxBallast": 150, "jumpStart": 1, "disableGasCutPenalty": 0, "sortOrder": null, "dynamicTrack": 1, "dynamicTrackEnabled": 0, "dynamicTrackStartValue": 100, "dynamicTrackRandomness": 0, "dynamicTrackTransferredGrip": 100, "dynamicTrackLapsToImproveGrip": 1}, "startDate": "2025-01-10T23:00:00Z", "endDate": "2025-01-11T23:00:00Z", "tournamentRound": []}], "tournamentBonusStructure": null, "cars": [{"id": 9, "code": "ktm_xbow_r", "title": "KTM X-Bow R", "brand": "KTM", "downloadUrl": null, "downloadHash": null, "folderHash": null, "skin": [{"id": 3, "carId": 9, "code": "08_orange_19", "title": "08_orange_19", "previewUrl": "https://update.squareonesoft.com/ac.content/cars/ktm_xbow_r/skins/08_orange_19/preview.jpg", "sortOrder": null, "downloadUrl": null, "downloadHash": null, "folderHash": null}, {"id": 2, "carId": 9, "code": "07_dark_grey_09", "title": "07_dark_grey_09", "previewUrl": "https://update.squareonesoft.com/ac.content/cars/ktm_xbow_r/skins/07_dark_grey_09/preview.jpg", "sortOrder": null, "downloadUrl": null, "downloadHash": null, "folderHash": null}, {"id": 4, "carId": 9, "code": "09_red_15", "title": "09_red_15", "previewUrl": "https://update.squareonesoft.com/ac.content/cars/ktm_xbow_r/skins/09_red_15/preview.jpg", "sortOrder": null, "downloadUrl": null, "downloadHash": null, "folderHash": null}, {"id": 7, "carId": 9, "code": "12_cyan_05", "title": "12_cyan_05", "previewUrl": "https://update.squareonesoft.com/ac.content/cars/ktm_xbow_r/skins/12_cyan_05/preview.jpg", "sortOrder": null, "downloadUrl": null, "downloadHash": null, "folderHash": null}, {"id": 6, "carId": 9, "code": "11_carbon_03", "title": "11_carbon_03", "previewUrl": "https://update.squareonesoft.com/ac.content/cars/ktm_xbow_r/skins/11_carbon_03/preview.jpg", "sortOrder": null, "downloadUrl": null, "downloadHash": null, "folderHash": null}, {"id": 5, "carId": 9, "code": "10_blue_02", "title": "10_blue_02", "previewUrl": "https://update.squareonesoft.com/ac.content/cars/ktm_xbow_r/skins/10_blue_02/preview.jpg", "sortOrder": null, "downloadUrl": null, "downloadHash": null, "folderHash": null}, {"id": 8, "carId": 9, "code": "13_light_grey_08", "title": "13_light_grey_08", "previewUrl": "https://update.squareonesoft.com/ac.content/cars/ktm_xbow_r/skins/13_light_grey_08/preview.jpg", "sortOrder": null, "downloadUrl": null, "downloadHash": null, "folderHash": null}, {"id": 9, "carId": 9, "code": "14_isotope_green_11", "title": "14_isotope_green_11", "previewUrl": "https://update.squareonesoft.com/ac.content/cars/ktm_xbow_r/skins/14_isotope_green_11/preview.jpg", "sortOrder": null, "downloadUrl": null, "downloadHash": null, "folderHash": null}, {"id": 10, "carId": 9, "code": "15_lemon_12", "title": "15_lemon_12", "previewUrl": "https://update.squareonesoft.com/ac.content/cars/ktm_xbow_r/skins/15_lemon_12/preview.jpg", "sortOrder": null, "downloadUrl": null, "downloadHash": null, "folderHash": null}]}], "tracks": [{"id": 3, "trackCode": "ks_highlands", "title": "Highlands Short", "outlineUrl": "https://update.squareonesoft.com/ac.content/tracks/ks_highlands/ui/layout_short/outline.png", "previewUrl": "https://update.squareonesoft.com/ac.content/tracks/ks_highlands/ui/layout_short/preview.png", "length": "1714", "configCode": "layout_short", "downloadUrl": null, "downloadHash": null, "folderHash": null, "trackCorners": 3}], "assists": null, "realism": null, "timeOfDay": null, "weather": null, "result": {"summary": {"totalLaps": 0, "totalLapMinutes": 0, "totalDistance": 0, "totalParticipants": 0}, "entries": []}}, "upcomingTournaments": []};

  function route(url) {
    var p = String(url).split("?")[0].replace(/\/+$/, "");
    if (/globalconfig\.json$/.test(p)) return CONFIG;
    if (!/\/api\//.test(p)) return undefined;
    p = p.slice(p.indexOf("/api/"));

    if (p === "/api/home") return HOME;
    if (p === "/api/home/tournaments") return TOURNAMENTS;

    var news = (HOME && HOME.news) || [];
    if (p.indexOf("/api/news/list") === 0) return news;
    if (p.indexOf("/api/news/") === 0) {
      var id = parseInt(p.split("/").pop(), 10);
      for (var i = 0; i < news.length; i++) if (news[i].id === id) return news[i];
      return news[0] || {};
    }

    var fin = TOURNAMENTS && TOURNAMENTS.finishedTournament;
    if (p === "/api/tournament/list") return fin ? [fin] : [];
    if (p.indexOf("/api/tournament/") === 0) {
      var tail = p.split("/").pop();
      if (/^\d+$/.test(tail) && fin && fin.id === parseInt(tail, 10)) return fin;
      return [];
    }
    return [];
  }

  var NativeXHR = window.XMLHttpRequest;
  function MockXHR() {
    var xhr = new NativeXHR();
    var self = this;
    var mocked = null;
    var handlers = {};

    this.open = function (method, url) {
      var data = route(url);
      if (data !== undefined) {
        mocked = data;
        self.readyState = 4;
        return;
      }
      mocked = null;
      return xhr.open.apply(xhr, arguments);
    };

    this.send = function () {
      if (mocked !== null) {
        self.status = 200;
        self.readyState = 4;
        self.response = self.responseType === "json" ? mocked : JSON.stringify(mocked);
        self.responseText = JSON.stringify(mocked);
        setTimeout(function () {
          if (typeof self.onreadystatechange === "function") self.onreadystatechange();
          if (typeof self.onload === "function") self.onload();
          (handlers.load || []).forEach(function (f) { f.call(self); });
          (handlers.loadend || []).forEach(function (f) { f.call(self); });
        }, 0);
        return;
      }
      return xhr.send.apply(xhr, arguments);
    };

    this.setRequestHeader = function () {
      if (mocked === null) return xhr.setRequestHeader.apply(xhr, arguments);
    };
    this.getAllResponseHeaders = function () {
      return mocked !== null ? "content-type: application/json" : xhr.getAllResponseHeaders();
    };
    this.getResponseHeader = function (n) {
      if (mocked !== null) return /content-type/i.test(n) ? "application/json" : null;
      return xhr.getResponseHeader(n);
    };
    this.abort = function () { if (mocked === null) xhr.abort(); };
    this.addEventListener = function (t, f) {
      (handlers[t] = handlers[t] || []).push(f);
      xhr.addEventListener(t, f);
    };
    this.removeEventListener = function () { xhr.removeEventListener.apply(xhr, arguments); };

    ["onerror", "ontimeout", "onabort", "onprogress"].forEach(function (k) {
      Object.defineProperty(self, k, {
        set: function (v) { xhr[k] = v; }, get: function () { return xhr[k]; },
      });
    });
    xhr.onreadystatechange = function () {
      if (mocked !== null) return;
      self.readyState = xhr.readyState; self.status = xhr.status;
      self.response = xhr.response; self.responseText = xhr.responseText;
      self.responseURL = xhr.responseURL;
      if (typeof self.onreadystatechange === "function") self.onreadystatechange();
      if (xhr.readyState === 4 && typeof self.onload === "function") self.onload();
    };
  }
  MockXHR.prototype.responseType = "";
  window.XMLHttpRequest = MockXHR;

  var nativeFetch = window.fetch;
  window.fetch = function (input) {
    var url = typeof input === "string" ? input : (input && input.url) || "";
    var data = route(url);
    if (data !== undefined) {
      return Promise.resolve(new Response(JSON.stringify(data), {
        status: 200, headers: { "Content-Type": "application/json" },
      }));
    }
    return nativeFetch.apply(window, arguments);
  };
})();
