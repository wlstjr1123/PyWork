$(function() {
    $("[name='per_page']").change(function() {
        let frm = $("[name='frm_per_page']");
        frm.attr('method', "POST");
        frm.attr('action', "/board/per_page/");
        frm.submit();
    });
});